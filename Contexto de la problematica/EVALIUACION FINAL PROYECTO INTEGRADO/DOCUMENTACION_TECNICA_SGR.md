# 1. ARQUITECTURA GENERAL DEL SISTEMA

El **Sistema de Gestión de Resultados (SGR)** está construido sobre **Django 6.1.1 (Python 3.14.4)** siguiendo el patrón arquitectónico **Modelo - Vista - Plantilla (MVT)** complementado con una capa de interoperabilidad **API RESTful** mediante **Django REST Framework + SimpleJWT + drf-spectacular (OpenAPI 3)**.

En producción opera sobre una instancia **AWS EC2 (Ubuntu 26.04.1 LTS)** con **Nginx** en el puerto `80 (HTTP)` como proxy inverso hacia el servicio `systemd` `sgr-django.service` (`127.0.0.1:8000`) y base de datos **MySQL 8.4.13** (`sgr_municipalidad`).

![Figura 1: Arquitectura General del Sistema SGR y Despliegue en AWS EC2.](diagramas/diagrama_arquitectura.png)

## 1.1 Descomposición Modular en Aplicaciones Django

| Módulo / App | Responsabilidad Técnica | Archivos Clave |
| :--- | :--- | :--- |
| **`Municipalidad`** | Configuración global (`settings.py`), enrutamiento raíz, dashboards por rol (`views.py`), 9 mantenedores CRUD (`views_mantenedores.py`), contexto territorial (`context_processors.py`) y recuperación de contraseña (`views_auth.py`). | `settings.py`, `views.py`, `views_mantenedores.py`, `context_processors.py`, `views_auth.py` |
| **`organizacion`** | Estructura municipal: `Delegacion`, `Rol`, `PerfilUsuario`, `CargoTipoGestion`, `Funcionario`, `Territorio`, `JuntaVecinos` y `ParticipacionJunta`. | `models.py`, `management/commands/poblar_datos.py` |
| **`actividades`** | Núcleo operativo: `TipoAtencion`, `SubAtencion`, `Vecino`, `AtencionCiudadana`, `Actividad`, `Evidencia`, `GestionSocial`; autocompletado AJAX por RUT, 5 estados unificados y bandeja de evidencias. | `models.py`, `views.py`, `urls.py` |
| **`agenda`** | Seguimiento intersectorial del **Tubo de Trabajo (`Compromiso`)**, tablero Kanban interactivo de 5 columnas y sincronización 1-a-1 con `Actividad`. | `models.py`, `views.py`, `urls.py` |
| **`resultados`** | Gestión del desempeño institucional: `ItemMeta`, `PeriodoEvaluacion`, `MetaFuncionario`, `IndicadorDelegacion`, algoritmo semáforo y vista **Mis Metas**. | `models.py`, `views.py`, `urls.py` |
| **`api`** | Servicios REST v1 (`/api/v1/`), tokens JWT (`/api/token/`), permisos (`IsAdminOrReadOnly`, `IsAdminUserRole`), manejador JSON de errores y serializadores diferenciados (Ley 19.628). | `permissions.py`, `serializers.py`, `views.py`, `exceptions.py` |

[[PAGEBREAK]]

# 2. DIAGRAMA DE REQUERIMIENTOS

El diagrama resume la relación entre requerimientos funcionales (`RF-01` a `RF-10`) y no funcionales (`RNF-01` a `RNF-05`), indicando explícitamente su estado final de entrega (**Completo** o **Parcial**).

![Figura 2: Diagrama de Requerimientos Funcionales y No Funcionales del SGR.](diagramas/diagrama_requerimientos.png)

---

# 3. DIAGRAMAS Y FICHAS DE CASOS DE USO

## 3.1 Diagrama General de Casos de Uso (`CU-01` a `CU-11`)

![Figura 3: Diagrama General de Casos de Uso — Actores RBAC, Sistema y Relaciones.](diagramas/diagrama_casos_uso.png)

## 3.2 Fichas Detalladas de Casos de Uso

| Ficha | Actor(es) | Precondiciones | Flujo Principal Resumido | Regla / Postcondición |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01 Iniciar Sesión y Contexto** | Todos | Cuenta `User` activa en BD. | 1) Acceder a `/login/`; 2) Validar credenciales o email; 3) Cargar `PerfilUsuario` y `delegacion_activa`. | Sesión `HttpOnly` activa; Administradores acceden a modo `TODAS` delegaciones. |
| **CU-02 Recuperar Clave** | Usuario + SMTP Gmail | Correo institucional registrado en `User.email`. | 1) Solicitar en `/recuperar/`; 2) Generar PIN 6D + token HMAC; 3) Enviar correo TLS; 4) Validar PIN (<=3 intentos, <=15 min); 5) Cambiar clave. | Token y PIN invalidados tras un solo consumo (`password` cifrada con PBKDF2). |
| **CU-03 Administrar Usuarios y Roles** | Administrador | Rol `ROL-ADM` o grupo `Administrador`. | 1) Ingresar a `/mantenedores/usuarios/` o `/roles/`; 2) Crear/editar cuenta; 3) Asignar rol institucional sincronizando `Group`. | Bloqueo por servidor (redirección y alerta) para `Supervisor` y `Administrativo`. |
| **CU-04 Mantenedores y Excel** | Admin / Supervisor | Autenticado en nivel Supervisor+. | 1) Consultar catálogo; 2) Crear/editar validando RUT Módulo 11 o códigos únicos; 3) Exportar `.xlsx`. | Integridad `RESTRICT` impide eliminar registros con movimientos activos. |
| **CU-05 Gestión Unificada (RUT AJAX)** | Operador / Admin | Tipos y subatenciones activos. | 1) Abrir `/actividades/nueva/`; 2) Buscar vecino por RUT vía AJAX; 3) Elegir tipo/subatención y uno de los 5 estados; 4) Activar derivación a Tubo y/o adjuntar foto; 5) Guardar. | Genera folio `GES-XXXXX` (o `SOC-XXXXX`), opcionalmente `TUB-XXXXX` y `EVI-YYYYMMDD-XXXX` en transacción atómica. |
| **CU-06 Ficha Social Multi-Etapa** | Gestor Social | Cuenta activa en delegación. | 1) Abrir `/actividades/social/nueva/`; 2) Registrar datos de vulnerabilidad/RSH, visitas y beneficios; 3) Guardar expediente. | Ficha vinculada a `Actividad` y filtrada bajo alcance personal. |
| **CU-07 Tablero Kanban (5 Estados)** | Todos (según propiedad) | Gestión derivada al Tubo (`ingreso_tubo=True`). | 1) Entrar a `/agenda/resumen/`; 2) Visualizar 5 columnas (`Ingresado`, `Pendiente`, `En Proceso`, `Atrasado`, `Realizado`); 3) Mover tarjeta propia (Admin mueve cualquiera). | Sincronización bidireccional 1-a-1 con `Actividad.estado` en BD. |
| **CU-08 Evidencias Fotográficas** | Operador / Supervisor | Gestión existente en BD. | 1) Subir foto al crear o desde detalle; 2) Supervisor revisa en `/actividades/evidencias/`; 3) Dictamina `Aprobada`, `Requiere Información` o `Rechazada`. | Solo `Aprobada` + `Cuantitativa` suma +1 al avance de meta; `Requiere Información` exige observación. |
| **CU-09 Metas y Semáforo SGR** | Todos | Período vigente activo. | 1) Supervisor asigna metas (`<=100%` ponderación); 2) Sistema calcula avance real; 3) Operador consulta `Mis Metas` y Supervisor el Semáforo Comunal. | Tope porcentual controlado y bloqueo si sumatoria de ponderaciones excede `100%`. |
| **CU-10 Consumir API REST v1** | Cliente API / App | Credenciales JWT válidas. | 1) Solicitar token en `/api/token/`; 2) Consultar `/api/v1/delegaciones/`, `vecinos/` o `gestiones/` con `Bearer`; 3) Probar en `/api/docs/`. | Serializadores diferenciados ocultan datos sensibles si el usuario no es Administrador. |

[[PAGEBREAK]]

# 4. DIAGRAMA DE CLASES Y REGLAS DE NEGOCIO

![Figura 4: Diagrama de Clases del Dominio (Modelos Django ORM y Capa API).](diagramas/diagrama_clases.png)

## 4.1 Principales Reglas de Negocio Implementadas

1. **Sincronización Bidireccional 1-a-1 de 5 Estados:** `Actividad.estado` y `Compromiso.estado` comparten exactamente cinco estados (`Ingresado <-> INGRESADO`, `Pendiente <-> PENDIENTE`, `En Proceso <-> EN PROCESO`, `Atrasado <-> ATRASADO`, `Realizado <-> REALIZADO`). Todo cambio desde edición de gestión o desde movimiento Kanban propaga el equivalente al registro vinculado. Además, `Actividad.estado_efectivo` exhibe `Atrasado` cuando la fecha compromiso venció manteniendo estado activo.
2. **Validación Estricta de Ponderaciones (`MetaFuncionario.clean()`):** la suma de ponderadores asignados a un funcionario dentro de un mismo período trimestral no puede exceder el **100%**. Las metas cuantitativas exigen valor positivo y pertenencia a un período activo vigente.
3. **Ponderación Exclusiva por Evidencia Aprobada y Cuantitativa:** una gestión registrada como `Cualitativa` o cuya evidencia esté `En Revisión`, `Requiere Información` o `Rechazada` **no** altera el porcentaje de cumplimiento en el Semáforo SGR.
4. **Control BOLA y Ocultamiento de Datos Sensibles (Ley N° 19.628):** los usuarios sin nivel de administración reciben vistas y respuestas JSON sin información sensible (RUT, dirección domiciliaria, teléfono, correo o notas reservadas), preservando los valores almacenados al ejecutar ediciones `PUT`/`PATCH`.
5. **Generación Automática de Folios Correlativos:** el servidor asigna prefijos auditables (`GES-`, `SOC-`, `ATC-`, `TUB-`, `EVI-YYYYMMDD-`, `D01..D04`, `ROL-`) impidiendo falsificación o colisiones de numeración.

[[PAGEBREAK]]

# 5. MODELO DE DATOS, NORMALIZACIÓN Y OPTIMIZACIÓN

![Figura 5: Modelo Entidad-Relación Oficial (MER) implementado en MySQL 8.4.13.](diagramas/MER.png)

## 5.1 Decisiones de Diseño, Normalización (3NF) y Prevención de Redundancia

- **Primera, Segunda y Tercera Forma Normal (3NF):**
  - Las entidades maestras (`Delegacion`, `Rol`, `Funcionario`, `Territorio`, `JuntaVecinos`, `Vecino`, `TipoAtencion`, `SubAtencion`, `ItemMeta`, `PeriodoEvaluacion`) están desacopladas mediante claves primarias autoincrementales (`id_*`) y referenciadas por claves foráneas (`ForeignKey`).
  - Se eliminó la duplicación de datos ciudadanos: `Actividad`, `AtencionCiudadana` y `ParticipacionJunta` referencian al padrón único `Vecino` (con `rut` único validado bajo Módulo 11), evitando repetir domicilios o teléfonos en cada trámite.
  - Se unificó la gestión operativa eliminando vistas redundantes (retiro de la lista duplicada `/agenda/`, centralizando la consulta filtrada en `/actividades/?filtro=tubo`).
- **Integridad Referencial (`on_delete`):** uso de `RESTRICT`/`PROTECT` en relaciones maestras con historial (`Rol`, `Delegacion`, `ItemMeta`) para impedir borrados accidentales que dejen atenciones huérfanas, y `SET_NULL` controlado donde se requiere conservar registros históricos.

## 5.2 Optimización de Consultas e Índices en Base de Datos

- **Índices automáticos y explícitos:** claves primarias (`AutoField`), restricciones `UNIQUE` sobre `codigo`, `rut`, `nombre` de delegación y código de evidencia, e índices B-Tree automáticos en todas las claves foráneas en InnoDB (`id_delegacion`, `id_funcionario`, `id_vecino`, `id_actividad`, `id_compromiso`, `id_periodo`).
- **Prevención del problema N+1:** las vistas y listados utilizan `select_related(...)` y `prefetch_related(...)` sobre relaciones frecuentes (`id_delegacion`, `id_funcionario`, `id_vecino`, `id_compromiso`, `evidencias`) y ordenamiento indexado en servidor.
- **Despacho estático separado:** Nginx sirve directamente `/static/` y `/media/` evitando sobrecargar el proceso Python de Django con archivos binarios o CSS/JS.

[[PAGEBREAK]]

# 6. ARQUITECTURA DE SEGURIDAD Y ROLES RBAC

![Figura 6: Diagrama de Roles RBAC, Permisos y Restricciones por Nivel.](diagramas/diagrama_roles_rbac.png)

## 6.1 Medidas de Seguridad Verificadas

- **Autenticación y Sesiones:** contraseñas con hash `PBKDF2-SHA256`, cookies de sesión seguras, protección `CSRF` en formularios y `JWT Bearer` (Access 60 min / Refresh 1 día con rotación) en la API REST.
- **Recuperación de Contraseña:** flujo dual con código numérico de 6 dígitos (expiración 15 min, máximo 3 intentos) y token `HMAC-SHA256` de un solo uso vía SMTP TLS (puerto 587).
- **Control de Acceso y Delegación:** `delegacion_context()` en `context_processors.py` restringe automáticamente los `QuerySet` de `Supervisor` y `Administrativo` a su delegación asignada (`perfil.delegacion_activa` o `delegaciones_autorizadas`), y solo `Administrador` (`ROL-ADM`) puede activar el modo comunal `TODAS`.
- **Protección de Archivos y Variables de Entorno:** imágenes de evidencia validadas vía `Pillow` y servidas bajo `/media/evidencias/`; secretos gestionados fuera del repositorio mediante `.env` (`python-dotenv`) y protegidos en `.gitignore`.
