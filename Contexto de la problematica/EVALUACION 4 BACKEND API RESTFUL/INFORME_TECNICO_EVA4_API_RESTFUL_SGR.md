# 1. INTRODUCCIÓN

## 1.1 Descripción General del Proyecto y Contexto Evaluativo
El **Sistema de Gestión de Resultados (SGR)** de la **Ilustre Municipalidad de La Serena** fue concebido inicialmente como una plataforma web bajo arquitectura Django MVT para centralizar atenciones vecinales, gestiones territoriales, tablero Kanban (Tubo de Trabajo), evidencias fotográficas y semáforo de metas trimestrales entre las cuatro delegaciones municipales (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro y Casco Histórico, `[D04]` Rural).

Para dar cumplimiento a la **Evaluación Sumativa #4 (Programación Back End — TI3V41)**, el sistema se extendió con una **capa de servicios API RESTful** mediante **Django REST Framework (DRF)**, autenticación stateless mediante **JSON Web Tokens (SimpleJWT)**, documentación interactiva **OpenAPI 3 / Swagger UI (`drf-spectacular`)** y controles avanzados de seguridad basados en recomendaciones de **Inteligencia Artificial Generativa** para proteger datos personales sensibles conforme a la **Ley N° 19.628**, habilitando la interoperabilidad con aplicaciones externas, clientes móviles y servicios institucionales desde **AWS EC2**.

---

# 2. ARQUITECTURA DE LA SOLUCIÓN API RESTFUL

La solución mantiene un diseño desacoplado en capas que integra clientes consumidores, proxy inverso **Nginx** en puerto `80`, **API RESTful (DRF + SimpleJWT + OpenAPI 3)**, núcleo **Django 6.1.1 (Python 3.14.4)** y persistencia relacional **MySQL 8.4.13** dentro de la instancia cloud **AWS EC2**.

![Figura 1: Arquitectura Lógica de la API RESTful SGR sobre Django, MySQL y AWS EC2.](diagramas/diagrama_arquitectura_api.png)

**Flujo lógico de una petición autenticada:**
1. El **Cliente Web / App / Swagger UI** solicita un par de tokens JWT enviando sus credenciales a `POST /api/token/`.
2. **Nginx** (puerto `80` en AWS EC2) reenvía la petición vía `proxy_pass` hacia `sgr-django.service` (`127.0.0.1:8000`).
3. **SimpleJWT** firma el `access` token (vigencia 60 minutos) y el `refresh` token (24 horas con rotación).
4. En consultas subsecuentes (`Authorization: Bearer <token>`), DRF valida identidad, aplica throttling (`60/min` anónimo, `300/min` autenticado), verifica permisos RBAC y restricciones anti-BOLA territoriales, selecciona el serializador correspondiente (`Admin` vs `Public/User`) y devuelve JSON estructurado desde **MySQL 8.4.13**.

[[PAGEBREAK]]

# 3. IMPLEMENTACIÓN DE DJANGO REST FRAMEWORK (DRF)

## 3.1 Configuración Base (`Municipalidad/settings.py` y `api/urls.py`)
En `settings.py` se registraron las aplicaciones `rest_framework`, `rest_framework_simplejwt` y `drf_spectacular`, junto con la configuración central:

```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_THROTTLE_CLASSES': (
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ),
    'DEFAULT_THROTTLE_RATES': {'anon': '60/min', 'user': '300/min'},
    'EXCEPTION_HANDLER': 'api.exceptions.custom_exception_handler',
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}
```

Las rutas de la API se organizan mediante `DefaultRouter` bajo `/api/`:
- Autenticación JWT: `POST /api/token/` y `POST /api/token/refresh/`
- Documentación OpenAPI 3: `/api/schema/`, `/api/docs/`, `/api/swagger/` y `/api/redoc/`
- Recursos CRUD RESTful (`/api/v1/`): `/api/v1/delegaciones/`, `/api/v1/vecinos/` y `/api/v1/gestiones/`

## 3.2 Endpoints RESTful Implementados (Mantenedores y Transacción)

| Recurso | ViewSet | Ruta Base | Métodos | Control de Acceso |
| :--- | :--- | :--- | :--- | :--- |
| **Mantenedor 1: Delegaciones** | `DelegacionViewSet` | `/api/v1/delegaciones/` | GET, POST, PUT, PATCH, DELETE | `IsAdminOrReadOnly`: lectura autenticados; escritura/borrado solo Administrador. |
| **Mantenedor 2: Vecinos** | `VecinoViewSet` | `/api/v1/vecinos/` | GET, POST, PUT, PATCH, DELETE | `IsAuthenticated`; `DELETE` solo Administrador (`IsAdminUserRole`). |
| **Transacción: Gestiones** | `ActividadViewSet` | `/api/v1/gestiones/` | GET, POST, PUT, PATCH, DELETE | `IsAuthenticated` + filtro BOLA; `DELETE` solo Admin. Filtros `?estado=` y `?delegacion=`. |

## 3.3 Serializers Diferenciados y Validaciones (`api/serializers.py`)
Para responder simultáneamente a la operación funcional y a la protección estricta de datos personales:

| Entidad | Serializer Perfil Administrador | Serializer Perfil Usuario / Operador |
| :--- | :--- | :--- |
| **Delegación** | `DelegacionAdminSerializer` (incluye `direccion`, `responsable`, `fecha_creacion`). | `DelegacionPublicSerializer` (solo datos públicos operativos: código, nombre, comuna, ámbito, foco, estado). |
| **Vecino** | `VecinoAdminSerializer` (incluye `rut`, `telefono`, `correo`, `direccion` reales). | `VecinoPublicSerializer` (omite completamente `rut`, `telefono`, `correo` y `direccion` en respuestas JSON mediante `_ocultar_campos_salida()`). |
| **Gestión (`Actividad`)** | `ActividadAdminSerializer` (datos de contacto, auditoría `usuario_creador`/`revisor`, `observacion_revision`, `id_compromiso`). | `ActividadUserSerializer` (omite `rut_solicitante`, `telefono`, `correo`, `direccion`, `contacto` y metadatos internos de revisión). |

## 3.4 Respuestas JSON Estructuradas y Manejo de Excepciones (`api/exceptions.py`)
El sistema implementa `custom_exception_handler` para garantizar respuestas JSON consistentes ante cualquier escenario sin filtrar trazas internas en producción:

| Código HTTP | Significado | Escenario Controlado en la API SGR |
| :---: | :--- | :--- |
| **`200 OK`** | Éxito en consulta o actualización | Respuesta de `GET`, `PUT`, `PATCH`, emisión/refresco JWT y Swagger. |
| **`201 Created`** | Recurso creado | Alta exitosa vía `POST` en `/api/v1/delegaciones/`, `vecinos/` o `gestiones/`. |
| **`204 No Content`** | Eliminación exitosa | Borrado autorizado vía `DELETE` ejecutado por `Administrador`. |
| **`400 Bad Request`** | Error de validación / integridad | RUT inválido, formato incorrecto de campo o `IntegrityError` capturado en JSON. |
| **`401 Unauthorized`** | No autenticado | Ausencia de cabecera `Authorization: Bearer` o token JWT expirado/inválido. |
| **`403 Forbidden`** | Sin permisos suficientes | Intento de escritura/eliminación en mantenedores o acceso a otra delegación por operador. |
| **`404 Not Found`** | Recurso inexistente | ID inexistente o fuera del ámbito territorial permitido al operador. |
| **`409 Conflict`** | Conflicto referencial | Intento de eliminar una entidad con dependencias protegidas (`ProtectedError`/`RestrictedError`). |
| **`500 Internal Error`** | Error inesperado | Respuesta JSON controlada sin exponer stacktraces internos. |

[[PAGEBREAK]]

# 4. SEGURIDAD Y RECOMENDACIONES BASADAS EN INTELIGENCIA ARTIFICIAL

## 4.1 Autenticación Stateless con JWT (`SimpleJWT`)
- **Emisión (`POST /api/token/`):** recibe `username` y `password`, retornando `access` (validez `60 minutos`) y `refresh` (validez `24 horas`).
- **Renovación (`POST /api/token/refresh/`):** emite un nuevo `access` token y rota automáticamente el `refresh` token (`ROTATE_REFRESH_TOKENS: True`).
- **Autorización por cabecera:** `AUTH_HEADER_TYPES = ('Bearer',)` obligatoria en todos los endpoints de negocio.

## 4.2 Control de Permisos y Mitigación Anti-BOLA (`api/permissions.py` y `api/views.py`)
- **`IsAdminOrReadOnly`:** permite métodos seguros (`GET`, `HEAD`, `OPTIONS`) a usuarios autenticados y exige pertenencia al grupo `Administrador` o `is_superuser` para mutaciones.
- **`IsAdminUserRole`:** restringe acciones críticas de borrado (`destroy`) exclusivamente al perfil `Administrador`.
- **Mitigación BOLA/IDOR (`obtener_delegaciones_autorizadas_api`):** un operador sin alcance comunal solo puede consultar/crear/editar gestiones dentro de su propia delegación asignada; al intentar manipular `id_delegacion` ajeno en `POST` o `PUT/PATCH`, el servidor lanza `PermissionDenied` (`403 Forbidden`).

## 4.3 Protección de Datos Sensibles (Perfil Administrador vs Usuario)
Los usuarios con perfil operativo o mínimos privilegios visualizan únicamente información operacional necesaria, garantizando la confidencialidad de los ciudadanos (Ley N° 19.628):
- **Ocultamiento completo en salida (`to_representation`):** `_ocultar_campos_salida()` elimina `rut`, `telefono`, `correo`, `direccion` y `contacto` del diccionario JSON devuelto al operador.
- **Preservación en edición parcial (`to_internal_value`):** `_preservar_sensibles_en_edicion()` conserva automáticamente los datos reales almacenados en BD si un operador envía un `PUT`/`PATCH` omitiendo campos sensibles (evitando borrar accidentalmente el teléfono o RUT real de un vecino).

## 4.4 Recomendaciones de Seguridad Obtenidas Mediante IA Generativa y Aplicadas
Durante el desarrollo asistido con Inteligencia Artificial Generativa se incorporaron seis recomendaciones críticas de hardening API:

| Recomendación Generada por IA | Vulnerabilidad Mitigada | Implementación Real en Código |
| :--- | :--- | :--- |
| **1. Filtrado estricto de QuerySet por delegación asignada** | **OWASP API1: BOLA / IDOR** | `obtener_delegaciones_autorizadas_api()` en `api/views.py` filtra `ActividadViewSet` y bloquea mutaciones sobre otras delegaciones. |
| **2. Eliminación total vs enmascaramiento parcial en API** | **OWASP API3: Excessive Data Exposure** | `_ocultar_campos_salida()` suprime los campos PII del JSON para operadores, superando el enmascaramiento débil. |
| **3. Preservación de campos ocultos y rechazo de `*`** | Corrupción silenciosa en `PUT/PATCH` | `_preservar_sensibles_en_edicion()` y `validar_formato_rut()` impiden guardar placeholders o borrar datos reales en actualizaciones parciales. |
| **4. Manejador global JSON de excepciones SQL** | Fuga de información interna (`500 HTML`) | `custom_exception_handler()` en `api/exceptions.py` traduce `ProtectedError` (`409`) e `IntegrityError` (`400`) a JSON limpio. |
| **5. Rate Limiting (Throttling) por usuario y anónimo** | **OWASP API4: Lack of Resources & Rate Limiting** | `AnonRateThrottle` (`60/min`) y `UserRateThrottle` (`300/min`) configurados en `REST_FRAMEWORK`. |
| **6. Sobrescritura de Enums en OpenAPI (`SPECTACULAR_SETTINGS`)** | Documentación inconsistente con BD | `ENUM_NAME_OVERRIDES` sincroniza `EstadoActividadEnum` con los 5 estados reales (`Ingresado`..`Realizado`). |

[[PAGEBREAK]]

# 5. DOCUMENTACIÓN SWAGGER / OPENAPI 3 Y EVIDENCIAS

## 5.1 Configuración en `drf-spectacular`
Se configuró `SPECTACULAR_SETTINGS` en `settings.py` con título institucional, descripción funcional, contacto, `COMPONENT_SPLIT_REQUEST: True`, `ENUM_NAME_OVERRIDES` (incluyendo los 5 estados de `Actividad`), esquemas `BearerAuth` / `jwtAuth` y decoradores `@extend_schema` / `@extend_schema_view` con `OpenApiExample` en cada endpoint.

Validación oficial del contrato OpenAPI 3 ejecutada con código de salida `0` (sin advertencias ni errores):
```bash
python manage.py spectacular --validate --file nul
```

## 5.2 Capturas Reales de Swagger UI en Ejecución

![Figura 2: Interfaz principal de Swagger UI (/api/docs/) mostrando especificación OpenAPI 3.0.](evidencias_api/01_swagger_ui.png)

![Figura 3: Modal Authorize de Swagger UI configurado con autenticación Bearer JWT.](evidencias_api/02_swagger_authorize.png)

![Figura 4: Endpoints JWT, Delegaciones y Gestiones documentados en Swagger con operaciones GET, POST, PUT, PATCH y DELETE.](evidencias_api/03_swagger_endpoints.png)

![Figura 5: Mantenedor 2 (Vecinos y Padrón Comunal) desplegado en Swagger UI con contrato OpenAPI 3.](evidencias_api/04_swagger_vecinos_detalle.png)

[[PAGEBREAK]]

# 6. DESPLIEGUE EN AWS EC2, CONECTIVIDAD Y RESULTADOS DE PRUEBAS

## 6.1 Configuración de Producción en AWS EC2
- **Instancia:** AWS EC2 Ubuntu `26.04.1 LTS`, IP Elástica pública **`3.213.246.194`**, región `us-east-1`.
- **Security Groups:** tráfico entrante permitido en `80/TCP` (HTTP público) y `22/TCP` (SSH administrado mediante llave privada `.pem`).
- **Entorno Virtual y Servicio:** `/home/ubuntu/SGR-Municipalidad/venv` (`Python 3.14.4`, `Django 6.1.1`), gestionado por `sgr-django.service` (`systemd`, `Restart=always`, variables aisladas en `.env`, sin claves en repositorio).
- **Proxy Web y Base de Datos:** **Nginx** en puerto `80` redirigiendo hacia `127.0.0.1:8000` y sirviendo `/static/` y `/media/`; motor **MySQL 8.4.13** (`sgr_municipalidad`) con migraciones aplicadas (`actividades.0011` y `agenda.0005`).

## 6.2 Puntos de Acceso Públicos (Sin Credenciales Expuestas)
- **Portal Web SGR:** `http://3.213.246.194/`
- **Swagger UI:** `http://3.213.246.194/api/docs/` (alias `/api/swagger/`)
- **Esquema OpenAPI 3:** `http://3.213.246.194/api/schema/`
- **Token JWT:** `http://3.213.246.194/api/token/` y `http://3.213.246.194/api/token/refresh/`
- **Endpoints RESTful v1:** `http://3.213.246.194/api/v1/delegaciones/`, `vecinos/`, `gestiones/`

*(Nota técnica de infraestructura: tras el último despliegue verificado en AWS EC2 con HTTP 200 en `/login/` y migraciones aplicadas, la instancia académica se detiene automáticamente fuera de horario de uso; se recuerda iniciar la instancia EC2 desde la consola AWS antes de iniciar la demostración presencial).*

## 6.3 Resultados Certificados de Pruebas (`test_api.py` y Verificación HTTP)

| Caso de Prueba | Métodos HTTP y Validación Ejecutada (`test_api.py`) | Resultado |
| :--- | :--- | :---: |
| **1. Autenticación JWT** | `POST /api/token/` y `/api/token/refresh/` — `test_01_autenticacion_jwt_emision_y_refresco`: emisión y rotación de tokens. | **OK** |
| **2. Seguridad 401** | `GET /api/v1/` — `test_02_seguridad_bloqueo_sin_token`: rechazo `401 Unauthorized` sin cabecera Bearer. | **OK** |
| **3. CRUD Delegaciones** | `GET, POST, PATCH, DELETE` — `test_03_crud_delegaciones_admin_y_operador`: CRUD Admin (`201`, `200`, `204`) y `403` operador. | **OK** |
| **4. Serializers Vecinos** | `GET, PUT, PATCH` — `test_04_serializadores_diferenciados_vecinos`: Admin ve datos reales; operador omite PII y la preserva al editar. | **OK** |
| **5. CRUD Gestiones** | `GET, POST, PATCH` — `test_05_transaccion_gestiones_crud_y_seguridad`: filtro BOLA territorial y ocultamiento de auditoría. | **OK** |
| **6. Swagger / OpenAPI** | `GET` — `test_06_endpoints_documentacion_swagger`: respuesta `200 OK` en `/api/schema/`, `/api/docs/` y `/api/swagger/`. | **OK** |

- **Resultado Global `test_api.py`:** `Ran 6 tests in 53.859s — OK`.
- **Verificación HTTP en servidor sin token:** `GET /api/v1/delegaciones/` -> `HTTP 401`, `GET /api/schema/` -> `HTTP 200`, `GET /api/docs/` -> `HTTP 200`.

[[PAGEBREAK]]

# 7. CONCLUSIONES Y CUMPLIMIENTO DE RÚBRICA

## 7.1 Reflexión Técnica
La implementación de la capa **API RESTful** transformó al SGR de una aplicación web monolítica en una plataforma interoperable moderna sin comprometer la confidencialidad de los vecinos de La Serena. La combinación de **JWT stateless**, control anti-BOLA por delegación, **serializadores diferenciados**, manejo uniforme de excepciones JSON y documentación **Swagger / OpenAPI 3** garantiza que futuras aplicaciones móviles o sistemas municipales externos puedan consumir los datos con seguridad auditada.

## 7.2 Matriz de Cumplimiento — Escala de Apreciación (`Eva Sumativa 4`)

| Criterio Evaluado en Rúbrica | Evidencia Implementada en el Proyecto | Nivel |
| :--- | :--- | :---: |
| **1. Configura correctamente Django REST Framework** | `INSTALLED_APPS`, `REST_FRAMEWORK`, `DefaultRouter` en `settings.py` y `api/urls.py`. | **Logrado (10/10)** |
| **2. Implementa endpoints RESTful para mantenedores y transacción** | `/api/v1/delegaciones/`, `/api/v1/vecinos/` y `/api/v1/gestiones/` con CRUD completo. | **Logrado (10/10)** |
| **3. Implementa autenticación JWT** | `SimpleJWT` en `/api/token/` y `/api/token/refresh/` con `Bearer` token y rotación. | **Logrado (10/10)** |
| **4. Genera respuestas JSON válidas y estructuradas** | `200`, `201`, `204`, `400`, `401`, `403`, `404`, `409`, `500` vía `custom_exception_handler`. | **Logrado (10/10)** |
| **5. Implementa control de acceso basado en roles** | `IsAdminOrReadOnly`, `IsAdminUserRole` y filtro territorial anti-BOLA. | **Logrado (10/10)** |
| **6. Protege adecuadamente la información sensible** | Serializadores diferenciados ocultando PII en salida y preservándola en edición parcial. | **Logrado (10/10)** |
| **7. Integra Swagger/OpenAPI de forma funcional** | `drf-spectacular` (`/api/docs/`, `/api/swagger/`, `/api/schema/`), botón `Authorize` y `spectacular --validate` OK. | **Logrado (10/10)** |
| **8. Aplica recomendaciones de seguridad mediante IA** | BOLA check, supresión PII, rechazo `*`, handler JSON, throttling y overrides OpenAPI. | **Logrado (10/10)** |
| **9. Despliega exitosamente la solución en AWS EC2** | Ubuntu `26.04.1 LTS`, `sgr-django.service`, Nginx `:80`, MySQL `8.4.13` en `3.213.246.194`. | **Logrado (10/10)** |
| **10. Presenta documentación y demostración técnica completa** | Informe técnico, código fuente `api/`, `test_api.py` (6/6 OK) y evidencias Swagger. | **Logrado (10/10)** |
