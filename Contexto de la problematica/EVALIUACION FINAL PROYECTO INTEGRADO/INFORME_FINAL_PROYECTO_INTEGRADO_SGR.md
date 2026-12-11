# 1. RESUMEN EJECUTIVO

## 1.1 Problema Municipal Abordado
La **Ilustre Municipalidad de La Serena** coordina la atención ciudadana y la ejecución de operativos comunitarios a través de cuatro delegaciones territoriales estratégicas: **`[D01]` Las Compañías**, **`[D02]` La Antena**, **`[D03]` Centro y Casco Histórico** y **`[D04]` Rural**. Previo al proyecto, cada delegación registraba atenciones, fichas sociales y compromisos en terreno mediante planillas Excel aisladas, cuadernos y mensajería informal, generando:
- Pérdida de trazabilidad entre la solicitud ciudadana inicial y su resolución territorial en terreno.
- Ausencia de respaldo probatorio validado para acreditar metas trimestrales de desempeño funcionario.
- Inconsistencias en el cálculo ponderado de indicadores comunales y demora en la consolidación gerencial.
- Exposición de datos personales sensibles de vecinos sin control de mínimos privilegios ni segmentación territorial.

## 1.2 Objetivo y Alcance Final de la Solución
El **Sistema de Gestión de Resultados (SGR)** es una plataforma web modular desarrollada en **Django 6.1.1 (Python 3.14.4)** con base de datos relacional **MySQL 8.4.13**, capa **API RESTful (DRF + SimpleJWT + OpenAPI 3)** y despliegue operativo en la nube **AWS EC2** (`http://3.213.246.194/`).

La solución centraliza el ciclo operativo municipal en cinco subsistemas integrados:
1. **Organización y Catálogos Maestros (`organizacion`):** 9 mantenedores CRUD con exportación Excel (`.xlsx`), validación de RUT Módulo 11 y cascada AJAX.
2. **Atenciones y Gestiones Unificadas (`actividades`):** registro de solicitudes (`ATC-`, `GES-`, `SOC-`), autocompletado de vecinos por RUT y carga simultánea o posterior de evidencias fotográficas (`EVI-`).
3. **Tubo de Trabajo Kanban (`agenda`):** tablero visual de **5 columnas sincronizadas 1-a-1** con el estado de las Gestiones (`Ingresado`, `Pendiente`, `En Proceso`, `Atrasado`, `Realizado`), control por propietario y detección automática de atrasos.
4. **Metas SGR y Semáforo Comunal (`resultados`):** asignación trimestral con límite estricto de ponderación `<= 100%`, ponderación condicionada por dictamen aprobatorio y vista **Mis Metas** para funcionarios.
5. **Interoperabilidad API REST (`api`):** endpoints JSON protegidos con JWT Bearer, serializadores diferenciados (ocultamiento de datos sensibles según rol) y documentación Swagger UI (`/api/docs/`).

## 1.3 Usuarios del Sistema
- **Administrador (`ROL-ADM`):** alcance comunal transversal, control de los 9 mantenedores (incluyendo Usuarios y Roles), selector multi-delegación y acceso total sin censura de datos.
- **Supervisor / Delegado / Verificador (`ROL-COORD`, `ROL-DEL`, `ROL-VERIF`):** supervisión territorial acotada a su delegación, asignación de metas, dictamen de evidencias e informes ejecutivos.
- **Administrativo / Operador (`ROL-OPE`, `ROL-GES`, `ROL-TER`, `ROL-DIS`):** operación bajo principio de mínimos privilegios, vista acotada a sus gestiones personales, progreso propio en **Mis Metas** y ocultamiento de datos sensibles de vecinos.

## 1.4 Estado General y Resultados de Verificación
El sistema se encuentra **operativo en AWS EC2** (`http://3.213.246.194/`). En la validación final ejecutada sobre la versión entregada: `manage.py check` y `spectacular --validate` cerraron con `0` errores, `test_api.py` aprobó `6/6` pruebas (`OK`), `test_suite.py` aprobó el 100% de sus aserciones manteniendo `21/21` modelos limpios tras la ejecución, `test_selenium.py` aprobó `6/6` flujos E2E en navegador Chrome (`48.83s`), y la verificación HTTP pública confirmó código `200` en `/login/` y `302` hacia `/agenda/resumen/` en `/agenda/`.

## 1.5 Propuesta de Valor e Impacto en la Gestión Municipal
El valor central del SGR radica en transformar el trabajo territorial disperso en **gestión municipal trazable, auditable y centrada en resultados reales**:
- **Para la Jefatura y Dirección Municipal:** visibilidad inmediata del cumplimiento de las 4 delegaciones mediante el **Semáforo Comunal**, eliminando consolidaciones manuales en hojas de cálculo y garantizando que cada meta contabilizada cuente con evidencia aprobada.
- **Para los Supervisores y Delegados:** control en tiempo real de cuellos de botella en el **Tablero Kanban de 5 estados**, segmentación territorial automática y dictamen formal de respaldos fotográficos en un único lugar.
- **Para los Funcionarios Operativos:** registro guiado sin duplicación (autocompletado de vecinos por RUT), carga simultánea de gestión y evidencia en un solo paso, y transparencia total sobre su avance individual en **Mis Metas**.
- **Para la Ciudadanía de La Serena:** atención más ordenada y resguardo efectivo de sus datos personales sensibles conforme a la **Ley N° 19.628**.

[[PAGEBREAK]]

# 2. REQUERIMIENTOS Y FUNCIONALIDADES IMPLEMENTADAS

## 2.1 Relación Necesidades del Cliente vs Solución y Grado de Cumplimiento

| Código | Necesidad del Cliente Municipal | Solución Implementada en el Sistema Final | Estado Final |
| :--- | :--- | :--- | :--- |
| **RF-01** | Acceso seguro y recuperación autónoma de contraseña | Login dual (usuario o correo institucional), PIN de 6 dígitos (máx. 3 intentos, 15 min) y enlace con token HMAC-SHA256 vía SMTP TLS. | **Completo** |
| **RF-02** | Control de acceso diferenciado y aislamiento por delegación | RBAC con 3 Grupos Django, 8 Roles institucionales y filtro territorial en `delegacion_context()`. | **Completo** |
| **RF-03** | Administración de catálogos institucionales y reportes | 9 mantenedores CRUD completos con búsqueda, validación de RUT Módulo 11 y exportación a Excel `.xlsx`. | **Completo** |
| **RF-04** | Atención vecinal ágil sin duplicar registros ciudadanos | Registro con folio `ATC-XXXXX`, cascada AJAX `TipoAtencion -> SubAtencion` y autocompletado por RUT. | **Completo** |
| **RF-05** | Seguimiento unificado de gestiones y compromisos en Tubo | **5 estados idénticos sincronizados 1-a-1** entre `/actividades/` y Kanban `/agenda/resumen/` + filtro `/actividades/?filtro=tubo` (eliminada lista duplicada). | **Completo** |
| **RF-06** | Expediente social multi-etapa y documentos adjuntos | Flujo social (`SOC-XXXXX`) implementado; adjuntos de respaldo soportados en formato imagen vía Pillow (no gestor documental PDF multipágina). | **Parcial** |
| **RF-07** | Cálculo objetivo de metas trimestrales y visibilidad operador | Bloqueo `sum(ponderador) <= 100%`, Semáforo tricolor SGR y panel **Mis Metas** visible al funcionario desde Dashboard y barra superior. | **Completo** |
| **RF-08** | Auditoría fotográfica y dictamen de evidencias | Carga simultánea al crear gestión o desde detalle; bandeja con dictamen (`Aprobada`, `Requiere Información`, `Rechazada`). | **Completo** |
| **RF-09** | Interoperabilidad externa segura y enmascaramiento de datos | API REST DRF + SimpleJWT + Swagger UI (`/api/docs/`) con ocultamiento de datos sensibles para operadores (Ley 19.628). | **Completo** |
| **RF-10** | Notificaciones ante movimientos y atrasos | Alertas visuales SweetAlert2 en web y columna `Atrasadas / Vencidas`; sin envío automático de correo al mover tarjetas Kanban. | **Parcial** |
| **RNF-01..03** | Seguridad, Usabilidad, Integridad de BD 3NF | Hashes PBKDF2, ORM parametrizado, paleta `#AD0000`, MySQL 8.4.13 InnoDB, índices PK/FK/Unique. | **Completo** |
| **RNF-04** | Despliegue cloud productivo y certificado SSL | AWS EC2 Ubuntu 26.04.1 LTS + Nginx puerto 80 operando HTTP `200`; certificado HTTPS/TLS con dominio propio y archivo SWAP en micro-instancia. | **Pendiente** |

**Síntesis de cumplimiento:** De los requerimientos comprometidos, los módulos operativos medulares quedaron **Completos**; 2 funcionalidades complementarias quedaron **Parciales** (adjunto PDF multipágina y notificaciones por correo en movimientos Kanban) y el endurecimiento de dominio HTTPS/SWAP quedó identificado como **Pendiente** de infraestructura para etapa de paso a dominio municipal definitivo.

[[PAGEBREAK]]

# 3. DISEÑO DE INTERFACES

## 3.1 Navegación, Identidad Visual Municipal y Decisiones de Usabilidad
La interfaz fue diseñada en **Django Templates** bajo un layout maestro (`templates/base.html`) que respeta la identidad corporativa de la Ilustre Municipalidad de La Serena:
- **Paleta cromática y tipografía:** rojo institucional **`#AD0000`** en encabezados y acentos, petróleo/azul contraste en acciones secundarias, tipografía **`Libre Baskerville`** para títulos institucionales y **`DM Sans`** para lectura operativa y tablas.
- **Navegación contextual de dos niveles:** barra principal por módulo (`Inicio`, `Gestiones`, `Tubo de Trabajo`, `Metas SGR` / `Mis Metas`, `Mantenedores CRUD`) y sub-barra contextual que adapta accesos directos según el perfil autenticado. Se eliminó el acceso duplicado en Tubo de Trabajo manteniendo `/actividades/?filtro=tubo`.
- **Validaciones y retroalimentación:** validación dual en cliente (campos requeridos, formato RUT) y en servidor (Módulo 11, suma de ponderaciones, observación obligatoria al devolver evidencia). Confirmaciones y alertas mediante **SweetAlert2**, diferenciando advertencias (`warning`) de errores reales.

## 3.2 Capturas de Pantalla de la Versión Final

![Figura 1: Pantalla de Acceso al Sistema SGR (`/login/`) con identidad institucional municipal.](capturas_finales/01_login.png)

![Figura 2: Dashboard Administrador con selector de delegación y resumen de Tubo de Trabajo.](capturas_finales/03_dashboard_admin.png)

![Figura 3: Dashboard Administrativo del funcionario mostrando acceso a Mis Metas SGR.](capturas_finales/11_dashboard_funcionario_mis_metas.png)

![Figura 4: Formulario Unificado de Nueva Gestión con derivación a Tubo y carga simultánea de evidencia.](capturas_finales/05_gestion_crear_evidencia.png)

![Figura 5: Libro General de Gestiones con filtro por tipo, pestaña Derivadas al Tubo y estados.](capturas_finales/04_gestiones_lista.png)

![Figura 6: Tablero Kanban de 5 columnas sincronizado 1-a-1 con Gestiones (sin lista redundante).](capturas_finales/06_kanban_5_estados.png)

![Figura 7: Bandeja de Evidencias y Verificación para dictamen de respaldos fotográficos.](capturas_finales/07_bandeja_evidencias.png)

![Figura 8: Semáforo de Cumplimiento de Metas SGR con clasificación por umbrales.](capturas_finales/08_semaforo_metas.png)

## 3.3 Adaptación Responsiva a Distintos Tamaños de Pantalla (`390×844 px`)
Las grillas CSS (`grid-template-columns: repeat(auto-fit, ...)`) y contenedores desplazables (`kanban-scroll-wrapper`, sub-barra horizontal) permiten operar el sistema sin pérdida de información en teléfonos móviles:

![Figura 9: Adaptación móvil responsiva del Dashboard principal (`390×844 px`).](capturas_finales/14_movil_dashboard.png)

![Figura 10: Adaptación móvil responsiva del Libro General de Gestiones (`390×844 px`).](capturas_finales/15_movil_gestiones.png)

![Figura 11: Adaptación móvil responsiva del Tablero Kanban de Tubo de Trabajo (`390×844 px`).](capturas_finales/16_movil_kanban.png)

[[PAGEBREAK]]

# 4. DOCUMENTACIÓN TÉCNICA ACTUALIZADA

## 4.1 Arquitectura General de la Solución
La plataforma separa limpiamente presentación, lógica de negocio, persistencia relacional e interoperabilidad REST sobre infraestructura cloud **AWS EC2 (Ubuntu 26.04.1 LTS)** con **Nginx** como proxy inverso en puerto `80`, servicio `systemd` `sgr-django.service` (`Django 6.1.1`) y **MySQL 8.4.13**.

![Figura 12: Diagrama de Arquitectura General del Sistema SGR en AWS EC2.](diagramas/diagrama_arquitectura.png)

## 4.2 Diagrama de Requerimientos

![Figura 13: Diagrama de Requerimientos Funcionales y No Funcionales del SGR.](diagramas/diagrama_requerimientos.png)

## 4.3 Diagrama General y Fichas de Casos de Uso

![Figura 14: Diagrama General de Casos de Uso (`CU-01` a `CU-11`) y Actores RBAC.](diagramas/diagrama_casos_uso.png)

| Ficha CU | Actor(es) | Precondiciones | Flujo Principal Resumido | Regla / Postcondición |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01 Login y Contexto** | Todos | Usuario activo en `auth_user`. | Validar credencial en `/login/`, cargar `PerfilUsuario` y fijar `delegacion_activa`. | Sesión `HttpOnly`; Administradores alternan a modo `TODAS`. |
| **CU-02 Recuperar Clave** | Usuario + SMTP | Correo registrado en `User.email`. | Solicitar PIN 6D en `/recuperar/`, validar en `/recuperar/validar/` y actualizar clave con token HMAC. | Máximo 3 intentos, vigencia 15 min, invalidación tras un uso. |
| **CU-03 Usuarios y Roles** | Administrador | Grupo `Administrador` (`ROL-ADM`). | Crear/editar usuario en `/mantenedores/usuarios/` asignando `Rol` y sincronizando `Group`. | Restricción bloqueada en servidor para Supervisor y Administrativo. |
| **CU-04 Mantenedores CRUD** | Admin / Supervisor | Sesión nivel Supervisor+. | Gestionar catálogos, validar RUT Módulo 11 y exportar `.xlsx`. | `on_delete=RESTRICT` protege integridad histórica. |
| **CU-05 Gestión Unificada** | Operador / Admin | Tipos y subatenciones activos. | Completar `/actividades/nueva/`, buscar vecino AJAX, elegir estado (5 opciones) y adjuntar foto. | Genera folio `GES`/`SOC`, opcionalmente `TUB` y `EVI` en transacción única. |
| **CU-06 Ficha Social** | Gestor Social | Usuario operativo autenticado. | Registrar expediente multi-etapa y seguimiento domiciliario en `/actividades/social/nueva/`. | Visibilidad restringida al propietario y supervisión territorial. |
| **CU-07 Tablero Kanban** | Todos (según rol) | Gestión derivada al Tubo. | Mover tarjeta en `/agenda/resumen/` entre las 5 columnas (`Ingresado`..`Realizado`). | Sincronización bidireccional 1-a-1 con `Actividad.estado`. |
| **CU-08 Evidencias** | Operador / Supervisor | Gestión existente en BD. | Adjuntar foto; Supervisor dictamina en `/actividades/evidencias/`. | Solo `Aprobada` + `Cuantitativa` incrementa avance de meta. |
| **CU-09 Metas y Semáforo** | Todos | Período trimestral activo. | Asignar ponderaciones (`<=100%`), calcular avance y mostrar **Mis Metas** / Semáforo. | Bloqueo ante ponderación total > `100%`. |
| **CU-10 API REST v1** | Cliente API | Token JWT Bearer válido. | Obtener JWT en `/api/token/`, consultar `/api/v1/*` o probar `/api/docs/`. | Serializadores diferenciados aplican ocultamiento Ley 19.628. |

## 4.4 Diagrama de Clases y Reglas de Negocio

![Figura 15: Diagrama de Clases del Dominio (4 Apps Django + Capa API).](diagramas/diagrama_clases.png)

**Principales reglas de negocio implementadas:**
1. **Sincronización 1-a-1 de 5 estados:** `Actividad` y `Compromiso` mantienen paridad exacta (`Ingresado <-> INGRESADO`, `Pendiente <-> PENDIENTE`, `En Proceso <-> EN PROCESO`, `Atrasado <-> ATRASADO`, `Realizado <-> REALIZADO`) desde edición, cambio Kanban o propiedad `estado_efectivo`.
2. **Regla matemática de metas (`MetaFuncionario`):** la sumatoria de `ponderador` por funcionario y período nunca puede superar `100%`; `avance_actual` solo pondera cuando `Evidencia.estado_validacion == 'Aprobada'` y `tipo_impacto == 'Cuantitativa'`.
3. **Privacidad de mínimos privilegios:** ocultamiento de datos sensibles de vecinos/gestiones para perfiles `Administrativo`/`Operador` tanto en vistas web como en API REST (`*OperadorSerializer`), preservando valores en ediciones parciales.

## 4.5 Modelo Entidad-Relación, Normalización y Optimización de BD

![Figura 16: Modelo Entidad-Relación Oficial (MER) implementado en MySQL 8.4.13.](diagramas/MER.png)

- **Normalización 3NF y prevención de redundancia:** las 21 tablas separan catálogos maestros (`Delegacion`, `Rol`, `Territorio`, `JuntaVecinos`, `ItemMeta`, `TipoAtencion`, `SubAtencion`) del padrón ciudadano (`Vecino`) y de las transacciones (`AtencionCiudadana`, `Actividad`, `Evidencia`, `Compromiso`, `MetaFuncionario`), eliminando duplicación de datos vecinales e impidiendo listas paralelas redundantes.
- **Restricciones e integridad:** claves foráneas con `RESTRICT`/`PROTECT` en maestros con historial y `SET_NULL` controlado en derivaciones opcionales; restricciones `UNIQUE` en `codigo`, `rut`, y nombres de delegación/rol.
- **Optimización:** índices B-Tree automáticos en PK/FK/Unique en InnoDB (`utf8mb4`), uso sistemático de `select_related()` / `prefetch_related()` en listados para evitar consultas N+1 y despacho directo de `/static/` y `/media/` mediante Nginx.

[[PAGEBREAK]]

# 5. SEGURIDAD DEL SISTEMA

![Figura 17: Diagrama de Roles RBAC, Grupos Django, Permisos y Privacidad Ley 19.628.](diagramas/diagrama_roles_rbac.png)

- **Autenticación y sesiones:** contraseñas cifradas con `PBKDF2-SHA256`, cookies de sesión seguras, protección `CSRF` en todos los formularios POST y tokens `JWT Bearer` (Access 60 min, Refresh 1 día rotativo) con limitación de tasa (`60/min` anónimo, `300/min` autenticado).
- **Recuperación de contraseña:** generación aleatoria de código de 6 dígitos (caducidad 15 minutos, máximo 3 intentos) y enlace con token criptográfico `HMAC-SHA256` de un solo uso enviado vía SMTP TLS (puerto 587).
- **Roles, permisos y acceso por delegación:** mapeo automático de los 8 roles (`ROL-ADM`..`ROL-DIS`) hacia los 3 grupos Django (`Administrador`, `Supervisor`, `Administrativo`). El procesador `delegacion_context()` bloquea la visualización cruzada entre delegaciones para `Supervisor` y `Administrativo`.
- **Validaciones en servidor y protección de datos/archivos:** validación de RUT Módulo 11, rechazo de entradas enmascaradas (`*`), bloqueo de BOLA/IDOR, ocultamiento de datos sensibles de vecinos/gestiones conforme a la **Ley N° 19.628**, validación de imágenes con `Pillow` bajo `/media/evidencias/` y aislamiento de secretos mediante archivo `.env` excluido del repositorio.

[[PAGEBREAK]]

# 6. TRABAJO COLABORATIVO Y EVIDENCIAS EN REPOSITORIO

El desarrollo se ejecutó bajo enfoque colaborativo sobre GitHub (`https://github.com/iScreamyy6/Backend`) combinando modelado inicial estructurado (Cascada) con iteraciones incrementales (Scrum).

| Integrante | Rol y Módulos Liderados | Evidencias en Repositorio Git (Ramas y Commits Reales) |
| :--- | :--- | :--- |
| **Emanuel Román Serón** | Arquitectura Django, Seguridad RBAC/JWT, Recuperación SMTP, Despliegue AWS EC2 y Documentación | Rama `modificaciones/Emanuel-templates-eva-2` (`8d48058`), rama `main`, commits `Rombo21` / `Emanuel Román` / `iScreamyy6`: `6cfafb9` (API JWT), `620d3db` / `2c092e8` (privacidad), `833273e` / `f44901b` (5 estados y fixes), `14efec4` (limpieza Tubo), `233885b` (RBAC). |
| **Benjamín Antipa** | Diseño UI Municipal, Plantillas Responsivas, Wireframes Interactivos y Vistas de Tablero | Rama `feature/contexto-modelo-db-templates` (`210fb22`), commits de interfaz y estilos `c6f3e62`, `f11e79f` (capturas), `c4f4ae4` (wireframes y guías). |
| **Álvaro Obregón** | Modelado Entidad-Relación (MySQL 8.4), Datos de Prueba, Plan y Ejecución de Pruebas QA | Rama `feature/contexto-modelo-db-templates` (`210fb22` — MER, script SQL y contexto), `c8b0c4e` / `97e3fe7` (`MER.png` 20+ tablas), `48291b0` (`test_suite.py` idempotente). |

**Acuerdos de trabajo aplicados:** mensajes de commit descriptivos bajo convención semántica (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `style:`), prohibición de subir archivos `.env` o llaves `.pem` mediante `.gitignore`, y ejecución obligatoria de `test_suite.py` y `test_api.py` antes de cada actualización productiva en AWS EC2.

[[PAGEBREAK]]

# 7. MANUAL DE USUARIO (RESUMEN OPERATIVO POR PERFIL)

*(El documento detallado completo se entrega adicionalmente en el archivo independiente `MANUAL_DE_USUARIO_SGR.pdf`.)*

1. **Acceso Universal (`/login/` y `/recuperar/`):** ingresar con usuario o correo institucional; ante olvido de clave solicitar PIN de 6 dígitos al correo registrado.
2. **Perfil Administrador:** desde `/` usar el selector superior de delegación (o `Todas las Delegaciones`), administrar los 9 catálogos en **Mantenedores CRUD** y descargar planillas `.xlsx`.
3. **Perfil Supervisor / Delegado:** supervisar avance en **Metas SGR -> Semáforo General**, asignar ponderaciones trimestrales (`<= 100%`) y dictaminar respaldos en **Gestiones -> Evidencias** (`Aprobada`, `Requiere Información`, `Rechazada`).
4. **Perfil Administrativo (Mínimos Privilegios):** consultar progreso propio en **Mis Metas** desde `/` o `/resultados/`, registrar solicitudes en `/actividades/nueva/` (con autocompletado RUT y evidencia simultánea), filtrar derivaciones en `/actividades/?filtro=tubo` y actualizar el estado de sus propias tarjetas en `/agenda/resumen/`.

![Figura 18: Vista de Gestiones protegidas para funcionario administrativo (`/actividades/`).](capturas_finales/12_gestiones_funcionario_protegido.png)

![Figura 19: Documentación interactiva OpenAPI 3 / Swagger UI (`/api/docs/`).](capturas_finales/13_api_swagger.png)

[[PAGEBREAK]]

# 8. MANUAL DE CONFIGURACIÓN E INSTALACIÓN (SÍNTESIS OPERATIVA)

*(El procedimiento paso a paso completo se entrega en `MANUAL_CONFIGURACION_E_INSTALACION_SGR.pdf` junto con `.env.example`, sin exponer contraseñas ni claves reales.)*

- **Requisitos verificados:** Python `3.14.4`, Django `6.1.1`, DRF `>= 3.15.0`, SimpleJWT `>= 5.3.0`, drf-spectacular `>= 0.27.0`, `mysqlclient==2.3.0`, MySQL `8.4.13`, Ubuntu `26.04.1 LTS` y Nginx `1.24+`.
- **Variables de entorno (`.env.example`):** define `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, parámetros `DB_*` (`sqlite` local / `mysql` producción) y `EMAIL_*` usando marcadores `<...>`.
- **Base de datos y datos iniciales:** crear esquema `sgr_municipalidad` (`utf8mb4`), ejecutar `python manage.py migrate`, `python manage.py poblar_datos` (o `python poblar_datos_limpios.py`) y `python manage.py createsuperuser`.
- **Despliegue y comprobación en AWS EC2:** servicio systemd `sgr-django.service` en `127.0.0.1:8000` detrás de **Nginx** en puerto `80`. URL productiva: **`http://3.213.246.194/`**. Verificación operativa: `curl -s -o /dev/null -w "%{http_code}\n" http://3.213.246.194/login/` (`200`).

[[PAGEBREAK]]

# 9. PLAN Y RESULTADOS DE PRUEBAS

*(El detalle completo de casos y bitácora se entrega además en `PLAN_Y_RESULTADOS_DE_PRUEBAS_SGR.pdf`.)*

## 9.1 Resultados Obtenidos en la Versión Final

| Verificación / Suite | Alcance | Esperado | Obtenido | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **`manage.py check`** | Integridad de configuración y modelos | 0 issues | `0 issues (0 silenced)` | **Aprobado** |
| **`spectacular --validate`** | Esquema OpenAPI 3 / Swagger | Exit code 0 sin warnings | Exit code `0` | **Aprobado** |
| **`test_api.py`** | 6 suites API REST, JWT y Ley 19.628 | `6/6 OK` | `Ran 6 tests in 53.859s — OK` | **Aprobado** |
| **`test_suite.py`** | Flujo completo Web + 5 estados + 21 modelos | 100% pass; `21/21` limpios | 100% pass; `21/21 OK - LIMPIO` | **Aprobado** |
| **HTTP en vivo AWS EC2** | `/login/` y `/agenda/` en `3.213.246.194` | `200` y `302 -> /agenda/resumen/` | `200` y `302 /agenda/resumen/` | **Aprobado** |

## 9.2 Discrepancias Detectadas, Correcciones y Repetición

| Defecto | Discrepancia Original | Corrección Aplicada | Repetición Final |
| :--- | :--- | :--- | :--- |
| **DEF-01** | Error / duplicidad al subir evidencia al crear gestión | Transacción unificada en `formulario_actividad` (`833273e`) | **Aprobado** |
| **DEF-02** | Modal falso "Error en Operación" al rechazar evidencia | Cambio a `messages.warning` en `detalle_evidencia` (`833273e`) | **Aprobado** |
| **DEF-03** | Estados desalineados entre Gestiones (`3`) y Kanban (`5`) | Migraciones `0011` y `0005` con sync 1-a-1 (`f44901b`) | **Aprobado** |
| **DEF-04** | Lista duplicada en `/agenda/` redundante con filtro | Eliminación de vista y redirect a `/agenda/resumen/` (`14efec4`) | **Aprobado** |
| **DEF-05** | Fuga de datos sensibles o BOLA en API para operadores | Serializadores diferenciados y validación BOLA (`620d3db`, `2c092e8`) | **Aprobado** |
| **DEF-06** | Saturación de RAM en EC2 (`951 MiB`, `0 B` swap) al correr suite | Reinicio de instancia, validación de suites en local y check HTTP EC2 | **Aprobado** |

## 9.3 Distinción entre Pruebas Fallidas y Pruebas No Ejecutadas
- **Pruebas Fallidas abiertas:** **0** (los 6 defectos `DEF-01`..`DEF-06` fueron resueltos y aprobados en su repetición).
- **Pruebas No Ejecutadas en la versión final:** (1) prueba de carga ApacheBench `ab` sobre `3.213.246.194` y (2) ejecución directa de `test_suite.py` dentro del servidor AWS EC2 — omitidas deliberadamente para proteger la disponibilidad de la instancia de `951 MiB` RAM sin swap antes de la defensa — y (3) envío SMTP externo interactivo en entorno local sin credenciales SMTP configuradas (cubierto mediante `console.EmailBackend` y validación de PIN/token).

[[PAGEBREAK]]

# 10. CONCLUSIONES Y RECOMENDACIONES

## 10.1 Grado de Cumplimiento y Limitaciones Conocidas
El SGR cumple integralmente los requerimientos funcionales medulares del municipio y las exigencias técnicas de la evaluación: unifica la gestión territorial de las 4 delegaciones, sincroniza en 5 estados el tablero Kanban y el libro de gestiones, blinda el acceso RBAC y los datos sensibles bajo la Ley N° 19.628, y opera en AWS EC2 (`http://3.213.246.194/`).

Como **limitaciones conocidas** identificadas durante las pruebas se registran: ausencia de certificado SSL HTTPS en la IP pública (sin dominio municipal asignado), memoria limitada (`951 MiB` sin swap) en la instancia actual de evaluación y soporte exclusivamente de imágenes (no PDF multipágina) en respaldos de evidencias.

## 10.2 Mejoras Propuestas Priorizadas

| Prioridad | Acción Recomendada | Impacto Esperado | Urgencia |
| :---: | :--- | :--- | :---: |
| **1 (Alta)** | Configurar archivo **SWAP (2 GB)** en la instancia Ubuntu AWS EC2 | Evita bloqueos por memoria insuficiente ante picos de carga o mantenimiento | **Inmediata** |
| **2 (Alta)** | Asociar dominio institucional y certificado **HTTPS TLS (Let's Encrypt)** en Nginx | Cifra credenciales y tokens JWT en tránsito | **Alta** |
| **3 (Media)** | Incorporar soporte de **adjuntos PDF multipágina** en Ficha Social y Evidencias | Cubre informes socioeconómicos extensos sin conversión previa | **Media** |
| **4 (Media)** | Agregar paginación asíncrona en Kanban y alertas por correo al vencer plazos | Escala el tablero sobre 200+ tarjetas activas | **Media** |

## 10.3 Propuesta de Plan de Mantención y Continuidad Operativa (Resumen)
*(El documento completo y proactivo se entrega en el archivo dedicado `PROPUESTA_PLAN_DE_MANTENCION_SGR.pdf` dentro de esta misma carpeta.)*

Para asegurar la vigencia tecnológica, estabilidad operativa y evolución controlada del SGR en la Municipalidad de La Serena, se establece un plan permanente bajo estándar **ISO/IEC 14764** estructurado en cuatro frentes:
- **Mantenimiento Preventivo (Diario / Semanal / Mensual):** respaldos diarios automatizados de base de datos MySQL (`mysqldump`), revisión de logs del servicio `sgr-django.service` y Nginx, aplicación de parches de seguridad en Ubuntu LTS y validación mensual de restauración en entorno de pruebas.
- **Mantenimiento Correctivo con SLA:** atención clasificada en 4 niveles de severidad (`P1` Crítico <= 2h, `P2` Alto <= 8h, `P3` Medio <= 48h, `P4` Bajo planificado), respaldada por regresión automatizada (`test_suite.py`, `test_api.py`, `test_selenium.py`) antes de pasar cambios a producción.
- **Mantenimiento Perfectivo y Optimizaciones (Trimestral):** ajuste de índices MySQL, limpieza de temporales multimedia, actualización controlada de librerías Django/DRF y calibración de semáforo al inicio de cada ciclo trimestral.
- **Mantenimiento Adaptativo y Escalabilidad:** hoja de ruta en tres fases para habilitar memoria SWAP (`2 GB`), certificado SSL/TLS con dominio municipal, soporte PDF multipágina en fichas sociales y migración a base de datos gestionada (Amazon RDS) + almacenamiento de evidencias (Amazon S3) si el volumen multi-delegación supera las metas iniciales.

[[PAGEBREAK]]

# 11. ANEXOS

## 11.1 Anexo A: Matriz de Trazabilidad Completa

| Req. | Caso de Uso | Módulo / Ruta | Prueba Automatizada / Evidencia | Estado |
| :--- | :--- | :--- | :--- | :---: |
| `RF-01` | `CU-01`, `CU-02` | `Municipalidad` (`/login/`, `/recuperar/`) | `test_suite.py` (Login + PIN 6D + Token HMAC) | **Aprobado** |
| `RF-02` | `CU-03`, `CU-11` | `organizacion`, `context_processors.py` | `test_suite.py` (RBAC, 403/302, filtro delegación) | **Aprobado** |
| `RF-03` | `CU-04` | `views_mantenedores.py` (`/mantenedores/*`) | `test_suite.py` (9 CRUDs + exportación `.xlsx`) | **Aprobado** |
| `RF-04` | `CU-05` | `actividades` (`/actividades/api/buscar-vecino/`) | `test_suite.py` + `test_api.py` (cascada y RUT) | **Aprobado** |
| `RF-05` | `CU-07` | `actividades` + `agenda` (`/agenda/resumen/`) | `test_suite.py` (sync 1-a-1 en 5 estados + redirect `/agenda/`) | **Aprobado** |
| `RF-06` | `CU-06` | `actividades` (`/actividades/social/nueva/`) | `test_suite.py` (Ficha social multi-etapa) | **Parcial** |
| `RF-07` | `CU-09` | `resultados` (`/resultados/`, `/`) | `test_suite.py` (suma <=100%, Mis Metas, Semáforo) | **Aprobado** |
| `RF-08` | `CU-08` | `actividades` (`/actividades/evidencias/`) | `test_suite.py` (evidencia simultánea, aprobación, rechazo) | **Aprobado** |
| `RF-09` | `CU-10` | `api` (`/api/token/`, `/api/v1/*`, `/api/docs/`) | `test_api.py` (`6/6 OK`) + `spectacular --validate` | **Aprobado** |

## 11.2 Anexo B: Documentos Entregables en la Carpeta `EVALIUACION FINAL PROYECTO INTEGRADO`
- **Informe Final Integrado:** `INFORME_FINAL_PROYECTO_INTEGRADO_SGR.pdf` (y `.md`)
- **Documentación Técnica:** `DOCUMENTACION_TECNICA_SGR.pdf` (y `.md`) + carpeta `diagramas/` (6 diagramas PNG)
- **Manual de Usuario:** `MANUAL_DE_USUARIO_SGR.pdf` (y `.md`) + carpeta `capturas_finales/` (16 capturas escritorio/móvil)
- **Manual de Configuración e Instalación:** `MANUAL_CONFIGURACION_E_INSTALACION_SGR.pdf` (y `.md`) + `.env.example`
- **Plan y Resultados de Pruebas:** `PLAN_Y_RESULTADOS_DE_PRUEBAS_SGR.pdf` (y `.md`)
- **Propuesta Plan de Mantención:** `PROPUESTA_PLAN_DE_MANTENCION_SGR.pdf` (y `.md`)
- **Presentación para Clientes y Guía de Defensa:** `PRESENTACION_CLIENTES_PROYECTO_INTEGRADO_SGR.pdf` y `GUIA_EXPOSICION_Y_DEFENSA_CLIENTES_SGR.pdf`

## 11.3 Anexo C: Enlaces Oficiales Autorizados
- **Aplicación en Producción (AWS EC2):** `http://3.213.246.194/`
- **Documentación API REST (Swagger UI):** `http://3.213.246.194/api/docs/`
- **Repositorio GitHub:** `https://github.com/iScreamyy6/Backend`
