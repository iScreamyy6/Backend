# 1. RESUMEN EJECUTIVO

## 1.1 Problema Municipal Abordado
La **Ilustre Municipalidad de La Serena** coordina la atención ciudadana, la asistencia social y la ejecución de operativos comunitarios a través de cuatro delegaciones territoriales estratégicas: **`[D01]` Las Compañías**, **`[D02]` La Antena**, **`[D03]` Centro y Casco Histórico** y **`[D04]` Rural**. Previo al desarrollo de esta solución, cada delegación registraba atenciones presenciales, fichas sociales y compromisos en terreno mediante planillas Excel aisladas, cuadernos físicos y mensajería informal, provocando cuatro problemáticas críticas:
- **Pérdida de trazabilidad territorial:** ausencia de un hilo único auditable entre la solicitud inicial del vecino y su resolución efectiva en terreno.
- **Metas trimestrales sin respaldo verificable:** desconexión entre el trabajo diario de los funcionarios y el cumplimiento ponderado de sus metas trimestrales de desempeño, dificultando auditorías y cuentas públicas.
- **Duplicidad y desfase de estados:** coexistencia de listas paralelas para gestiones y seguimientos pendientes, generando inconsistencias y detección tardía de compromisos vencidos.
- **Exposición de datos personales sensibles:** visualización abierta de RUT, domicilios, teléfonos y antecedentes socioeconómicos en archivos compartidos, sin aplicar mínimos privilegios ni aislamiento por delegación.

## 1.2 Objetivo y Alcance Final de la Solución
El **Sistema de Gestión de Resultados (SGR)** tiene por objetivo centralizar, estandarizar y transparentar el ciclo completo de atención ciudadana, seguimiento territorial y evaluación de metas institucionales de las cuatro delegaciones municipales de La Serena. La solución entregada corresponde a una plataforma web modular desarrollada en **Django 6.1.1 (Python 3.14.4)** con base de datos relacional **MySQL 8.4.13**, capa de interoperabilidad **API RESTful (Django REST Framework + SimpleJWT + OpenAPI 3)** y despliegue productivo en **AWS EC2** (`http://3.213.246.194/`).

El alcance funcional implementado integra cinco subsistemas acoplados:
1. **Organización y Catálogos Maestros (`organizacion`):** administración de 9 mantenedores CRUD institucionales con validación de RUT chileno (Módulo 11), búsqueda multicriterio, cascada dependiente AJAX y exportación inmediata a Excel (`.xlsx`).
2. **Atenciones y Gestiones Unificadas (`actividades`):** registro de solicitudes con folios correlativos automáticos (`ATC-`, `GES-`, `SOC-`), autocompletado de vecinos existentes por RUT, ficha social multi-etapa y carga simultánea o diferida de evidencias fotográficas (`EVI-`).
3. **Tubo de Trabajo Kanban (`agenda`):** tablero visual interactivo de **5 columnas sincronizadas 1-a-1** con el estado del Libro de Gestiones (`Ingresado`, `Pendiente`, `En Proceso`, `Atrasado`, `Realizado`), control de edición por propietario y alerta automática de plazos vencidos.
4. **Metas SGR y Semáforo Comunal (`resultados`):** asignación de metas trimestrales con restricción matemática estricta `sum(ponderador) <= 100%`, incremento condicionado exclusivamente a evidencias cuantitativas aprobadas, Semáforo tricolor gerencial y panel **Mis Metas** para funcionarios.
5. **Interoperabilidad API REST (`api`):** endpoints JSON versión 1 (`/api/v1/`) autenticados con `JWT Bearer`, serializadores diferenciados que ocultan datos sensibles a perfiles operativos y documentación interactiva Swagger UI (`/api/docs/`).

## 1.3 Usuarios del Sistema
- **Administrador (`ROL-ADM`):** alcance comunal transversal sobre las 4 delegaciones (selector individual o vista consolidada `Todas las Delegaciones`), control exclusivo de los mantenedores de Usuarios y Roles, edición transversal y acceso completo al padrón ciudadano.
- **Supervisor / Delegado / Verificador (`ROL-COORD`, `ROL-DEL`, `ROL-VERIF`):** supervisión acotada estrictamente a su delegación autorizada, asignación de metas trimestrales, dictamen formal en la Bandeja de Evidencias (`Aprobada`, `Requiere Información`, `Rechazada`) y emisión de reportes ejecutivos.
- **Funcionario Administrativo / Operador (`ROL-OPE`, `ROL-GES`, `ROL-TER`, `ROL-DIS`):** operación diaria bajo principio de mínimos privilegios, visualización acotada a sus propias gestiones y tarjetas Kanban, consulta transparente de su avance en **Mis Metas** y ocultamiento automático de datos personales sensibles de los vecinos.

## 1.4 Propuesta de Valor e Impacto en la Gestión Municipal
El SGR transforma el registro disperso en **gestión pública trazable, auditable y orientada a resultados**:
- **Para la Dirección y Jefaturas Municipales:** visibilidad instantánea del desempeño de las 4 delegaciones mediante el **Semáforo Comunal**, asegurando que cada punto porcentual reportado esté respaldado por evidencia aprobada.
- **Para Delegados y Supervisores Territoriales:** identificación inmediata de cuellos de botella y compromisos vencidos en el **Tablero Kanban de 5 estados**, eliminando reuniones de cuadratura manual.
- **Para Funcionarios Operativos y Gestores Sociales:** ahorro de tiempo gracias al autocompletado ciudadano por RUT, carga conjunta de gestión y fotografía en un solo paso, y claridad permanente sobre sus metas individuales en **Mis Metas**.
- **Para los Vecinos de La Serena:** atención más expedita sin repetir antecedentes entre oficinas y resguardo efectivo de su privacidad conforme a la **Ley N° 19.628**.

## 1.5 Estado General de Verificación
La versión final entregada fue validada integralmente con datos municipales ficticios verosímiles: `manage.py check` y `spectacular --validate` registraron `0` errores; `test_api.py` aprobó `6/6` casos (`OK`); `test_suite.py` aprobó el 100% de sus validaciones dejando `21/21` modelos limpios (`BASELINE == FINAL`); y `test_selenium.py` aprobó `6/6` flujos End-to-End en navegador Google Chrome real (`48.83 s`, `0` residuos).

[[PAGEBREAK]]

# 2. REQUERIMIENTOS Y FUNCIONALIDADES IMPLEMENTADAS

## 2.1 Relación Necesidades del Cliente vs Solución y Grado de Cumplimiento
La siguiente tabla relaciona cada necesidad levantada junto al cliente municipal con la funcionalidad efectivamente construida en la versión final del SGR, distinguiendo con total transparencia qué quedó **Completo**, **Parcial** o **Pendiente**:

| Código | Necesidad del Cliente Municipal | Solución Implementada en la Versión Final Entregada | Estado Final |
| :--- | :--- | :--- | :---: |
| **RF-01** | Acceso seguro y recuperación autónoma de contraseña institucional | Inicio de sesión dual (usuario o correo), recuperación mediante PIN numérico de 6 dígitos (vigencia 15 min, máx. 3 intentos) y enlace con token `HMAC-SHA256` de un solo uso vía SMTP TLS. | **Completo** |
| **RF-02** | Control de acceso por cargo y aislamiento entre delegaciones | Modelo RBAC con 3 Grupos Django, 8 Roles institucionales y procesador `delegacion_context()` que aísla consultas por territorio. | **Completo** |
| **RF-03** | Administración estandarizada de catálogos maestros y reportes | 9 mantenedores CRUD completos con búsqueda, integridad referencial, validación de RUT Módulo 11 y exportación a Excel (`.xlsx`). | **Completo** |
| **RF-04** | Registro ágil de atención ciudadana sin duplicar vecinos | Formulario con folio `ATC-XXXXX`, cascada dinámica AJAX `TipoAtencion -> SubAtencion` y autocompletado instantáneo por RUT. | **Completo** |
| **RF-05** | Seguimiento coherente entre Gestiones y Tubo de Trabajo | **5 estados idénticos sincronizados 1-a-1** entre `/actividades/` y Kanban `/agenda/resumen/` + pestaña `/actividades/?filtro=tubo` (eliminada lista redundante). | **Completo** |
| **RF-06** | Expediente social multi-etapa y respaldo documental | Ficha social multi-etapa (`SOC-XXXXX`) operativa con adjuntos fotográficos verificados vía `Pillow`; no incluye aún visor/gestor de PDF multipágina. | **Parcial** |
| **RF-07** | Evaluación objetiva de metas trimestrales y visibilidad al funcionario | Validación `sum(ponderador) <= 100%`, Semáforo tricolor SGR y vista **Mis Metas** accesible para el funcionario desde Dashboard y navegación superior. | **Completo** |
| **RF-08** | Respaldo fotográfico y auditoría formal por jefatura | Subida de evidencia simultánea al crear la gestión o desde su ficha; bandeja supervisora con dictamen (`Aprobada`, `Requiere Información`, `Rechazada`). | **Completo** |
| **RF-09** | Interoperabilidad externa segura con protección de privacidad | API RESTful v1 (`DRF` + `SimpleJWT` + Swagger `/api/docs/`) con serializadores diferenciados que enmascaran datos sensibles para operadores. | **Completo** |
| **RF-10** | Alertas ante cambios de estado y compromisos atrasados | Alertas interactivas `SweetAlert2` en plataforma y detección automática en columna `Atrasadas / Vencidas`; sin despacho automático de correos al mover tarjetas Kanban. | **Parcial** |
| **RNF-01..03** | Seguridad de credenciales, identidad municipal e integridad 3NF | Hash `PBKDF2-SHA256`, consultas ORM parametrizadas, diseño institucional `#AD0000` responsivo y esquema MySQL 8.4.13 InnoDB normalizado (21 tablas). | **Completo** |
| **RNF-04** | Operación productiva en nube AWS y endurecimiento SSL/SWAP | Instancia AWS EC2 Ubuntu 26.04.1 LTS con `systemd` y Nginx puerto `80` operativa; asociación de dominio municipal con certificado HTTPS/TLS y memoria SWAP `2 GB`. | **Pendiente** |

**Balance de cumplimiento:** Todos los módulos operativos críticos para la gestión diaria de las delegaciones quedaron **Completos (100% funcionales)**; dos capacidades complementarias quedaron en estado **Parcial** (`RF-06` soporte PDF multipágina y `RF-10` avisos por correo ante movimientos Kanban) y el endurecimiento de infraestructura con dominio municipal propio HTTPS + archivo SWAP quedó planificado como **Pendiente** para la Etapa 1 del Plan de Mantención.

[[PAGEBREAK]]

# 3. DISEÑO DE INTERFACES

## 3.1 Navegación, Identidad Visual Municipal y Validaciones
La interfaz de usuario se construyó sobre **Django Templates** utilizando una plantilla maestra unificada (`templates/base.html`) alineada con la línea gráfica de la Ilustre Municipalidad de La Serena:
- **Identidad visual institucional:** uso consistente del color rojo corporativo **`#AD0000`** en barras superiores, encabezados y acciones primarias, complementado con azul institucional (`#1E3A8A`) y fondos neutros de alto contraste; tipografía **`Libre Baskerville`** para títulos institucionales y **`DM Sans`** para formularios, indicadores y tablas densas.
- **Navegación contextual por perfil:** barra superior principal organizada por procesos municipales (`Inicio`, `Gestiones`, `Tubo de Trabajo`, `Metas SGR` / `Mis Metas`, `Mantenedores CRUD`) acompañada de una sub-barra contextual que habilita u oculta opciones según el rol activo. Para evitar confusión operativa, se eliminó la vista lista duplicada en `/agenda/`, concentrando el tablero visual en `/agenda/resumen/` y el listado tabular en `/actividades/?filtro=tubo`.
- **Validaciones en cliente y servidor:** controles HTML5 y máscaras preventivas en navegador combinados con validación estricta en servidor (algoritmo Módulo 11 de RUT, tope `100%` en ponderaciones, obligatoriedad de observación al devolver o rechazar evidencias y prevención de registros con datos enmascarados). La retroalimentación visual emplea modales y notificaciones **SweetAlert2** que distinguen claramente confirmaciones (`success`), advertencias de negocio (`warning`) y errores (`error`).

## 3.2 Capturas de la Versión Final (Escritorio `1440×900 px`)
Todas las vistas finales utilizan registros ficticios pero verosímiles y representativos del quehacer municipal de La Serena:

![Figura 1: Portal de Inicio de Sesión (`/login/`) con identidad visual de la Municipalidad de La Serena.](capturas_finales/01_login.png)

![Figura 2: Dashboard Comunal del Administrador con selector de delegación y resumen ejecutivo.](capturas_finales/03_dashboard_admin.png)

![Figura 3: Libro General de Gestiones (`/actividades/`) con filtros por tipo, pestaña Derivadas al Tubo y estados.](capturas_finales/04_gestiones_lista.png)

![Figura 4: Tablero Kanban de 5 columnas (`/agenda/resumen/`) sincronizado 1-a-1 con el estado de las Gestiones.](capturas_finales/06_kanban_5_estados.png)

## 3.3 Adaptación Responsiva a Distintos Tamaños de Pantalla (`390×844 px`)
Mediante grillas CSS adaptables (`grid-template-columns: repeat(auto-fit, ...)`) y contenedores desplazables horizontales (`kanban-scroll-wrapper`), los funcionarios de terreno pueden operar el sistema desde teléfonos móviles sin pérdida de controles ni desbordamiento:

![Figura 5: Vista móvil responsiva (`390×844 px`) del Dashboard principal.](capturas_finales/14_movil_dashboard.png)

![Figura 6: Vista móvil responsiva (`390×844 px`) del Libro General de Gestiones.](capturas_finales/15_movil_gestiones.png)

![Figura 7: Vista móvil responsiva (`390×844 px`) del Tablero Kanban de Tubo de Trabajo.](capturas_finales/16_movil_kanban.png)

[[PAGEBREAK]]

# 4. DOCUMENTACIÓN TÉCNICA ACTUALIZADA

## 4.1 Arquitectura General y Descomposición Modular
El SGR implementa el patrón **Modelo - Vista - Plantilla (MVT)** de **Django 6.1.1 (Python 3.14.4)** junto a una capa **API RESTful** desacoplada con **Django REST Framework, SimpleJWT y drf-spectacular (OpenAPI 3.0)**. En producción opera sobre **AWS EC2 (Ubuntu 26.04.1 LTS)** con **Nginx** como proxy inverso en el puerto `80 (HTTP)`, servicio administrado `systemd` (`sgr-django.service`) y motor relacional **MySQL 8.4.13**.

![Figura 8: Diagrama de Arquitectura General del Sistema SGR y Despliegue en AWS EC2.](diagramas/diagrama_arquitectura.png)

| Módulo / Aplicación | Responsabilidad Técnica dentro de la Arquitectura | Archivos Principales |
| :--- | :--- | :--- |
| **`Municipalidad`** | Configuración central (`settings.py`), enrutamiento raíz (`urls.py`), dashboards diferenciados por perfil (`views.py`), 9 mantenedores CRUD (`views_mantenedores.py`), aislamiento territorial (`context_processors.py`) y flujo de autenticación/recuperación (`views_auth.py`). | `settings.py`, `views.py`, `views_mantenedores.py`, `context_processors.py`, `views_auth.py` |
| **`organizacion`** | Estructura orgánica municipal y territorial: `Delegacion`, `Rol`, `PerfilUsuario`, `CargoTipoGestion`, `Funcionario`, `Territorio`, `JuntaVecinos` y `ParticipacionJunta`. | `models.py`, `management/commands/poblar_datos.py` |
| **`actividades`** | Operación ciudadana y probatoria: `TipoAtencion`, `SubAtencion`, `Vecino`, `AtencionCiudadana`, `Actividad`, `Evidencia`, `GestionSocial`, autocompletado AJAX por RUT, 5 estados unificados y bandeja de verificación. | `models.py`, `views.py`, `urls.py` |
| **`agenda`** | Seguimiento intersectorial del **Tubo de Trabajo (`Compromiso`)**, tablero Kanban interactivo de 5 columnas y sincronización bidireccional 1-a-1 con `Actividad`. | `models.py`, `views.py`, `urls.py` |
| **`resultados`** | Evaluación institucional trimestral: `ItemMeta`, `PeriodoEvaluacion`, `MetaFuncionario`, `IndicadorDelegacion`, algoritmo de Semáforo SGR y panel **Mis Metas**. | `models.py`, `views.py`, `urls.py` |
| **`api`** | Servicios REST v1 (`/api/v1/`), emisión/rotación JWT (`/api/token/`), permisos RBAC (`IsAdminOrReadOnly`), serializadores diferenciados por rol (Ley N° 19.628) y manejador JSON de excepciones. | `permissions.py`, `serializers.py`, `views.py`, `exceptions.py` |

## 4.2 Diagrama de Requerimientos
El siguiente diagrama modela la cobertura funcional (`RF-01` a `RF-10`) y los atributos de calidad no funcionales (`RNF-01` a `RNF-05`) verificados sobre el sistema entregado:

![Figura 9: Diagrama de Requerimientos Funcionales y No Funcionales del SGR.](diagramas/diagrama_requerimientos.png)

## 4.3 Diagrama General de Casos de Uso y Fichas Detalladas

![Figura 10: Diagrama General de Casos de Uso (`CU-01` a `CU-11`) y Actores RBAC.](diagramas/diagrama_casos_uso.png)

| Ficha Caso de Uso | Actor(es) | Precondiciones | Flujo Principal Detallado | Reglas y Postcondición |
| :--- | :--- | :--- | :--- | :--- |
| **CU-01 Iniciar Sesión y Contexto** | Todos los perfiles | Cuenta `User` activa y `PerfilUsuario` asociado. | 1) Ingresar usuario o correo en `/login/`; 2) Validar hash `PBKDF2`; 3) Cargar rol, grupo RBAC y fijar `delegacion_activa` en sesión. | Cookie `HttpOnly` emitida; solo `ROL-ADM` puede conmutar a vista `TODAS`. |
| **CU-02 Recuperar Contraseña** | Usuario + Servidor SMTP | Correo institucional registrado en `User.email`. | 1) Solicitar recuperación en `/recuperar/`; 2) Generar PIN 6D y token `HMAC-SHA256`; 3) Enviar correo TLS; 4) Validar PIN en `/recuperar/validar/` y actualizar clave. | Vigencia máxima de 15 minutos, tope de 3 intentos fallidos e invalidación inmediata tras un uso. |
| **CU-03 Gestionar Usuarios y Roles** | Administrador | Pertenecer a `ROL-ADM` / grupo `Administrador`. | 1) Acceder a `/mantenedores/usuarios/` o `/roles/`; 2) Crear o editar cuenta y delegación; 3) Asignar rol institucional sincronizando `auth_group`. | Bloqueo estricto en servidor (`302`/`403`) ante intentos de `Supervisor` o `Administrativo`. |
| **CU-04 Operar Mantenedores CRUD** | Admin / Supervisor | Sesión autenticada nivel Supervisor o superior. | 1) Consultar uno de los catálogos autorizados; 2) Crear/editar validando códigos únicos y RUT Módulo 11; 3) Descargar reporte con `Exportar a Excel`. | Restricción `RESTRICT` impide borrar registros maestros con historial asociado. |
| **CU-05 Registrar Gestión Unificada** | Operador / Admin | Tipos y subatenciones vigentes en catálogo. | 1) Abrir `/actividades/nueva/`; 2) Consultar RUT vía AJAX para autocompletar vecino; 3) Definir clasificación y estado (5 opciones); 4) Opcionalmente derivar al Tubo y adjuntar foto; 5) Guardar. | Crea `GES-XXXXX` (o `SOC-XXXXX`), `TUB-XXXXX` y `EVI-YYYYMMDD-XXXX` dentro de una sola transacción atómica. |
| **CU-06 Registrar Ficha Social** | Gestor Social / Admin | Usuario operativo autenticado en delegación. | 1) Ingresar a `/actividades/social/nueva/`; 2) Completar antecedentes RSH, vulnerabilidad, visita domiciliaria y beneficio; 3) Guardar ficha. | Expediente vinculado a `Actividad` con visibilidad acotada a propietario y jefatura territorial. |
| **CU-07 Operar Tablero Kanban** | Todos (según propiedad) | Gestión derivada al Tubo (`ingreso_tubo=True`). | 1) Abrir `/agenda/resumen/`; 2) Visualizar tarjetas distribuidas en las 5 columnas; 3) Ejecutar transición de estado sobre tarjeta propia (o cualquiera si es Admin). | Sincronización bidireccional inmediata `Compromiso.estado <-> Actividad.estado`. |
| **CU-08 Dictaminar Evidencias** | Operador / Supervisor | Gestión registrada con evidencia fotográfica. | 1) Operador carga respaldo; 2) Supervisor abre `/actividades/evidencias/`; 3) Evalúa imagen e impacto y dictamina `Aprobada`, `Requiere Información` o `Rechazada`. | Solo `Aprobada` + `Cuantitativa` suma `+1` a la meta; devolver o rechazar exige observación y emite alerta `warning`. |
| **CU-09 Gestionar Metas y Semáforo** | Todos | Período trimestral vigente activo. | 1) Supervisor asigna metas verificando ponderación acumulada `<= 100%`; 2) Sistema recalcula porcentaje real; 3) Supervisor revisa Semáforo y funcionario consulta **Mis Metas**. | Bloqueo automático si la suma de ponderadores supera `100%` en el período. |
| **CU-10 Consumir API RESTful v1** | Cliente API / Integración | Credenciales válidas para emitir token JWT. | 1) Autenticar en `POST /api/token/`; 2) Invocar `/api/v1/delegaciones/`, `vecinos/` o `gestiones/` enviando `Authorization: Bearer <token>`; 3) Explorar contrato en `/api/docs/`. | Respuestas JSON filtradas por delegación y enmascaradas según rol para cumplir la Ley N° 19.628. |

## 4.4 Diagrama de Clases y Reglas de Negocio

![Figura 11: Diagrama de Clases del Dominio (Modelos ORM de las Apps Django y Capa API).](diagramas/diagrama_clases.png)

**Principales reglas de negocio implementadas en el dominio:**
1. **Paridad y sincronización bidireccional 1-a-1 de 5 estados:** `Actividad.estado` y `Compromiso.estado` utilizan exactamente cinco estados equivalentes (`Ingresado <-> INGRESADO`, `Pendiente <-> PENDIENTE`, `En Proceso <-> EN PROCESO`, `Atrasado <-> ATRASADO`, `Realizado <-> REALIZADO`). Cualquier edición en el formulario de Gestión actualiza su tarjeta Kanban asociada y cualquier movimiento en el Kanban actualiza instantáneamente la Gestión. Adicionalmente, `Actividad.estado_efectivo` marca como `Atrasado` todo registro activo cuya `fecha_compromiso` haya expirado.
2. **Restricción matemática de ponderación (`MetaFuncionario.clean()`):** la sumatoria de `ponderador` de todas las metas asignadas a un funcionario en un mismo trimestre no puede exceder el **100%**, exigiendo metas mayores a cero y período activo.
3. **Acreditación condicionada de avance:** los registros con impacto `Cualitativa` o cuyas evidencias permanezcan `En Revisión`, `Requiere Información` o `Rechazada` **no** incrementan `avance_actual`, evitando distorsiones o autovalidaciones sin supervisión.
4. **Principio de mínimos privilegios y preservación en edición parcial:** los perfiles `Administrativo`/`Operador` reciben vistas HTML y cargas JSON sin campos sensibles (`rut`, `direccion`, `telefono`, `correo`, observaciones reservadas). En actualizaciones `PUT`/`PATCH`, el servidor preserva intactos los valores originales almacenados en base de datos e impide inyectar cadenas enmascaradas (`*`).
5. **Numeración correlativa inmutable:** el backend genera automáticamente códigos únicos con prefijo institucional (`D01..D04`, `ROL-`, `ATC-`, `GES-`, `SOC-`, `TUB-`, `EVI-YYYYMMDD-`), garantizando trazabilidad histórica sin colisiones.

## 4.5 Modelo Entidad-Relación, Normalización y Optimización de Base de Datos

![Figura 12: Modelo Entidad-Relación Oficial (MER) implementado sobre MySQL 8.4.13 (21 tablas).](diagramas/MER.png)

- **Decisiones de diseño y Normalización en Tercera Forma Normal (3NF):**
  - El esquema relacional de **21 tablas** separa estrictamente los **catálogos maestros** (`Delegacion`, `Rol`, `Territorio`, `JuntaVecinos`, `TipoAtencion`, `SubAtencion`, `ItemMeta`, `PeriodoEvaluacion`), el **padrón único ciudadano** (`Vecino`) y las **entidades transaccionales** (`AtencionCiudadana`, `Actividad`, `GestionSocial`, `Evidencia`, `Compromiso`, `MetaFuncionario`, `IndicadorDelegacion`).
  - Cada atributo no clave depende únicamente de la clave primaria de su tabla: los datos demográficos y de contacto del ciudadano residen una sola vez en `Vecino` (con `rut` único validado), siendo referenciados mediante clave foránea desde atenciones, gestiones y directivas vecinales.
- **Integridad referencial:** las relaciones hacia catálogos maestros aplican `on_delete=models.RESTRICT` / `PROTECT` para impedir eliminaciones que dejen gestiones históricas huérfanas, utilizando `SET_NULL` controlado únicamente en vínculos opcionales.
- **Optimización del motor MySQL 8.4 (InnoDB / `utf8mb4`):** índices B-Tree automáticos en todas las claves primarias, claves foráneas (`id_delegacion`, `id_funcionario`, `id_vecino`, `id_actividad`, `id_compromiso`, `id_periodo`) y columnas `UNIQUE` (`codigo`, `rut`); uso sistemático de `select_related()` y `prefetch_related()` en vistas de listado y tableros para eliminar el problema de consultas `N+1`; y entrega directa de `/static/` y `/media/` desde Nginx sin pasar por el intérprete Python.

[[PAGEBREAK]]

# 5. SEGURIDAD DEL SISTEMA

## 5.1 Modelo de Roles RBAC y Aislamiento por Delegación
La seguridad de acceso implementa un esquema **RBAC (Role-Based Access Control)** de doble nivel que vincula los **8 roles municipales** con **3 grupos de permisos Django** (`Administrador`, `Supervisor` y `Administrativo`), reforzado por aislamiento territorial obligatorio en el procesador `delegacion_context()`:

![Figura 13: Diagrama de Roles RBAC, Grupos Django, Permisos y Protección Ley N° 19.628.](diagramas/diagrama_roles_rbac.png)

| Grupo Django | Roles Institucionales Asociados | Alcance Territorial | Permisos Clave y Restricciones en Servidor |
| :--- | :--- | :--- | :--- |
| **`Administrador`** | `ROL-ADM` (Administrador General SGR) | **Comunal (`TODAS` o `D01..D04`)** | Control total de los 9 mantenedores CRUD (único autorizado en Usuarios y Roles), edición transversal de Kanban, dictamen de evidencias y visualización completa de datos ciudadanos. |
| **`Supervisor`** | `ROL-COORD`, `ROL-DEL`, `ROL-VERIF` | **Delegación asignada** | Acceso a catálogos operativos (sin Usuarios ni Roles), asignación de metas (`<= 100%`), dictamen en Bandeja de Evidencias y Semáforo de su jurisdicción. |
| **`Administrativo`** | `ROL-OPE`, `ROL-GES`, `ROL-TER`, `ROL-DIS` | **Personal dentro de su delegación** | Creación y seguimiento de sus propias gestiones y tarjetas Kanban, carga de evidencias, vista **Mis Metas** y **ocultamiento de datos personales sensibles** (Ley N° 19.628). |

## 5.2 Autenticación, Recuperación, Validaciones en Servidor y Protección de Datos
- **Autenticación web y API:** almacenamiento de contraseñas mediante `PBKDF2-SHA256` con sal aleatoria, cookies de sesión `HttpOnly`, tokens anti-falsificación `CSRF` en cada petición `POST` web, y autenticación stateless **`JWT Bearer`** en la API REST (`Access Token` de 60 minutos, `Refresh Token` rotativo de 24 horas) acompañada de limitación de tasa (`throttling` de `60/min` para clientes anónimos y `300/min` para usuarios autenticados).
- **Recuperación segura de contraseña:** mecanismo dual que envía por SMTP TLS (puerto `587`) un **PIN numérico aleatorio de 6 dígitos** (caducidad estricta de 15 minutos y bloqueo al tercer intento fallido) junto con un enlace firmado mediante token criptográfico **`HMAC-SHA256`** de consumo único.
- **Validaciones en servidor y prevención OWASP / BOLA:** verificación matemática de RUT Módulo 11 en backend, validación de pertenencia territorial en vistas web y en `obtener_delegaciones_autorizadas_api()` para bloquear ataques *Broken Object Level Authorization (BOLA/IDOR)* con código `403 Forbidden`, consultas 100% parametrizadas vía Django ORM contra inyección SQL y manejador `custom_exception_handler` que devuelve errores JSON estandarizados sin exponer trazas internas.
- **Protección de datos personales (Ley N° 19.628) y archivos:** supresión en servidor de campos sensibles (`rut`, `telefono`, `correo`, `direccion`) para perfiles operativos tanto en plantillas como en `*OperadorSerializer`; verificación binaria de imágenes subidas mediante la librería **`Pillow`** almacenadas fuera del código en `/media/evidencias/`; y aislamiento total de credenciales mediante variables de entorno (`.env` excluido en `.gitignore`).

[[PAGEBREAK]]

# 6. TRABAJO COLABORATIVO Y EVIDENCIAS EN REPOSITORIO

## 6.1 Distribución de Responsabilidades y Contribuciones Verificables
El proyecto fue desarrollado colaborativamente por los tres integrantes del equipo utilizando control de versiones **Git sobre GitHub** (`https://github.com/iScreamyy6/Backend`), combinando una fase inicial estructurada de modelado con sprints iterativos de construcción, pruebas y despliegue:

| Integrante | Rol Principal y Módulos Liderados | Evidencias Verificables en GitHub (Ramas y Commits Reales) |
| :--- | :--- | :--- |
| **Emanuel Román Serón** | Arquitectura Backend Django, Seguridad RBAC/JWT, Recuperación SMTP, Sincronización Kanban, Despliegue AWS EC2 y Documentación Integrada | Rama `modificaciones/Emanuel-templates-eva-2` (`8d48058`) y rama `main`: `6cfafb9` (API REST JWT + OpenAPI), `620d3db` y `2c092e8` (ocultamiento datos sensibles Ley 19.628 y anti-BOLA), `833273e` y `f44901b` (evidencia simultánea, fix rechazo y 5 estados 1-a-1), `14efec4` (retiro lista redundante Tubo), `233885b` (RBAC), `3bdd48b` (migración de datos representativos y entorno systemd EC2). |
| **Benjamín Antipa** | Diseño de Interfaces con Identidad Municipal, Maquetación Responsiva, Wireframes Interactivos y Vistas de Tableros | Rama `feature/contexto-modelo-db-templates` (`210fb22`), commits de diseño visual e interfaz `c6f3e62` (vistas y estilos institucionales `#AD0000`), `f11e79f` (registro visual de interfaces), `c4f4ae4` (wireframes navegables y flujos de usuario). |
| **Álvaro Obregón** | Modelado Entidad-Relación (MySQL 8.4), Scripts de Poblamiento Representativo, Plan y Ejecución de Pruebas QA | Rama `feature/contexto-modelo-db-templates` (`210fb22` — MER, DDL SQL y análisis de contexto), `c8b0c4e` y `97e3fe7` (`MER.png` normalizado de 21 tablas), `48291b0` (`test_suite.py` idempotente sobre los 21 modelos) y bitácoras de ejecución QA. |

**Prácticas colaborativas aplicadas por el equipo:** uso de convención semántica de mensajes (`feat:`, `fix:`, `docs:`, `test:`, `style:`, `chore:`), resguardo estricto de secretos fuera del repositorio (`.env` y llaves `.pem` bloqueados por `.gitignore`), revisión cruzada antes de fusionar en `main` y ejecución obligatoria de las baterías `test_suite.py`, `test_api.py` y `test_selenium.py` previo a cada actualización en AWS EC2.

[[PAGEBREAK]]

# 7. MANUAL DE USUARIO

El presente Manual de Usuario instruye paso a paso cómo acceder y realizar las operaciones principales del **Sistema de Gestión de Resultados (SGR)** en su versión final (`http://3.213.246.194/`), organizado según cada perfil institucional.

## 7.1 Requisitos de Acceso, Inicio de Sesión y Recuperación de Contraseña
- **Requisitos:** computador de escritorio o teléfono móvil conectado a red con navegador actualizado (Chrome, Edge o Firefox) y cuenta institucional activa.
- **Pasos para iniciar sesión:**
  1. Abrir `http://3.213.246.194/login/` en el navegador (ver *Figura 1* en Sección 3).
  2. Ingresar su **Nombre de Usuario o Correo Institucional** y su **Contraseña**.
  3. Hacer clic en **Ingresar al Sistema**. El portal cargará automáticamente el panel y la delegación asociada a su cargo.
- **Pasos para recuperar contraseña en caso de olvido:**
  1. En la pantalla de acceso, seleccionar **¿Olvidó su contraseña? Recupérela aquí** (`/recuperar/`).
  2. Digitar su correo institucional registrado y presionar **Enviar Código de Verificación**.
  3. Revisar la bandeja de entrada del correo: recibirá un **código PIN de 6 dígitos** (válido por 15 minutos, máximo 3 intentos) y un enlace seguro de un solo uso.
  4. Ingresar el código en `/recuperar/validar/` y registrar su nueva contraseña en `/recuperar/nueva-clave/`.

![Figura 14: Pantalla de recuperación autónoma de contraseña mediante código PIN al correo (`/recuperar/`).](capturas_finales/02_recuperar_clave.png)

## 7.2 Operación del Perfil Administrador (`ROL-ADM`)
El **Administrador** supervisa de forma transversal las cuatro delegaciones municipales y administra los 9 catálogos maestros del sistema:
1. **Conmutar entre delegaciones o vista comunal:** en la esquina superior derecha del **Dashboard Administrador** (ver *Figura 2*), desplegar el selector territorial para filtrar por una delegación específica (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro, `[D04]` Rural) o elegir **Todas las Delegaciones**.
2. **Administrar los 9 Mantenedores CRUD:**
   - Hacer clic en **Mantenedores CRUD** en la barra principal (`/mantenedores/delegaciones/`).
   - Seleccionar en la sub-barra cualquiera de los 9 catálogos: `Delegaciones`, `Roles`, `Usuarios`, `Ítems y Metas`, `Tipo Atención`, `Sub Atención`, `Vecinos`, `Territorios` o `Juntas Vecinos`.
   - Presionar **+ Agregar / Nuevo** para crear un registro (el sistema valida automáticamente códigos únicos y dígito verificador de RUT chileno).
   - Utilizar el buscador superior para filtrar registros o presionar **Exportar a Excel** para descargar de inmediato la planilla `.xlsx` actualizada.

![Figura 15: Mantenedor CRUD de Vecinos con datos completos y exportación Excel disponible para Administrador.](capturas_finales/09_mantenedor_vecinos_admin.png)

## 7.3 Operación del Perfil Supervisor / Delegado (`ROL-COORD`, `ROL-DEL`, `ROL-VERIF`)
El **Supervisor o Delegado** conduce el desempeño operativo de su propia delegación, asigna metas y audita las evidencias subidas por su equipo:
1. **Monitorear su jurisdicción territorial:** al iniciar sesión accede al **Dashboard Supervisor**, prefiltrado automáticamente en su delegación asignada, con indicadores de gestiones activas, compromisos en el Tubo y accesos rápidos de supervisión.

![Figura 16: Dashboard del perfil Supervisor / Delegado acotado a su jurisdicción territorial.](capturas_finales/10_dashboard_supervisor.png)

2. **Asignar Metas Trimestrales y consultar el Semáforo SGR:**
   - Ingresar a **Metas SGR -> Semáforo General** (`/resultados/`) para inspeccionar el nivel de cumplimiento clasificado en **Óptimo (`>= 80%`, verde)**, **Alerta (`60% - 79.9%`, amarillo)** o **Crítico (`< 60%`, rojo)**.
   - Para asignar una nueva meta trimestral a un funcionario de su delegación, ingresar a **Asignación de Metas**, elegir el funcionario, período activo, ítem coherente, meta numérica (`> 0`) y porcentaje ponderador (el sistema verifica automáticamente que la suma total del funcionario no supere el **`100%`**).

![Figura 17: Semáforo de Cumplimiento de Metas SGR por funcionario y delegación (`/resultados/`).](capturas_finales/08_semaforo_metas.png)

3. **Revisar y dictaminar respaldos en la Bandeja de Evidencias:**
   - Acceder a **Gestiones -> Evidencias** (`/actividades/evidencias/`).
   - Abrir la evidencia pendiente (`EVI-YYYYMMDD-XXXX`), inspeccionar la fotografía adjunta y el tipo de impacto (`Cuantitativa` o `Cualitativa`).
   - Emitir uno de los tres dictámenes oficiales:
     - **Aprobada:** valida formalmente el respaldo; si la gestión es cuantitativa, incrementa automáticamente el avance de la meta vinculada.
     - **Requiere Información:** solicita corrección al funcionario exigiendo redactar una observación obligatoria.
     - **Rechazada:** descarta el respaldo dejando constancia de la observación mediante aviso de advertencia, sin sumar avance a la meta.

![Figura 18: Bandeja de Evidencias y Verificación para dictamen supervisor (`/actividades/evidencias/`).](capturas_finales/07_bandeja_evidencias.png)

## 7.4 Operación del Perfil Funcionario Administrativo / Operador (`ROL-OPE`, `ROL-GES`, `ROL-TER`, `ROL-DIS`)
El **Funcionario Administrativo u Operador Territorial** trabaja bajo principio de **mínimos privilegios**: registra atenciones y gestiones, rinde evidencias, mueve sus tarjetas en el Kanban y consulta su propio avance de metas:
1. **Consultar su progreso personal en "Mis Metas":**
   - Desde su pantalla de **Inicio** (`/`) o haciendo clic en **Mis Metas** (`/resultados/`) en la barra superior, el funcionario visualiza el detalle actualizado de sus metas trimestrales asignadas, su avance validado y su porcentaje ponderado individual.

![Figura 19: Dashboard del Funcionario Administrativo con acceso directo a su progreso en Mis Metas.](capturas_finales/11_dashboard_funcionario_mis_metas.png)

2. **Registrar una Nueva Gestión con derivación al Tubo y evidencia simultánea:**
   - Ingresar a **Gestiones -> + Nueva Gestión** (`/actividades/nueva/`).
   - Seleccionar **Tipo de Atención** y **Sub Atención** (el listado secundario se filtra automáticamente en cascada).
   - Ingresar el **RUT del vecino solicitante**: si ya se encuentra en el padrón comunal, el formulario autocompleta automáticamente su nombre sin duplicar fichas.
   - Seleccionar el estado inicial entre los **5 estados oficiales** (`Ingresado`, `Pendiente`, `En Proceso`, `Atrasado`, `Realizado`).
   - Si el caso requiere seguimiento en tablero, activar el interruptor **¿Derivar al Tubo de Trabajo?** e indicar la fecha compromiso (generará folio `TUB-XXXXX`).
   - Si ya dispone del respaldo fotográfico, adjuntar la imagen directamente en la sección **Evidencia Fotográfica** del mismo formulario y presionar **Guardar Gestión**.

![Figura 20: Formulario unificado de Nueva Gestión con autocompletado RUT, derivación al Tubo y evidencia simultánea.](capturas_finales/05_gestion_crear_evidencia.png)

3. **Consultar sus Gestiones con protección de datos sensibles y actualizar el Tablero Kanban:**
   - En **Gestiones** (`/actividades/`), el funcionario visualiza únicamente sus registros asignados o creados, observando que los datos sensibles de contacto/domicilio de vecinos se mantienen resguardados conforme a la Ley N° 19.628. Para ver en tabla solo las gestiones enviadas al tablero, basta pulsar la pestaña **Derivadas al Tubo** (`/actividades/?filtro=tubo`).
   - En **Tubo de Trabajo** (`/agenda/resumen/`, ver *Figura 4*), utilizar los botones de avance o retroceso sobre sus propias tarjetas para moverlas entre `1. Ingresados`, `2. Pendientes`, `3. En Proceso`, `4. Atrasadas / Vencidas` y `5. Realizadas`; el estado se sincroniza de inmediato en el Libro General de Gestiones.

![Figura 21: Vista protegida del Libro de Gestiones para un perfil operativo bajo mínimos privilegios.](capturas_finales/12_gestiones_funcionario_protegido.png)

## 7.5 Consulta de Documentación API REST (Swagger UI)
Los integradores autorizados pueden explorar el catálogo de endpoints RESTful v1, probar autenticación `JWT Bearer` y verificar esquemas JSON directamente desde la interfaz interactiva OpenAPI 3 disponible en `http://3.213.246.194/api/docs/`:

![Figura 22: Interfaz interactiva OpenAPI 3 / Swagger UI de la API RESTful SGR (`/api/docs/`).](capturas_finales/13_api_swagger.png)

[[PAGEBREAK]]

# 8. MANUAL DE CONFIGURACIÓN E INSTALACIÓN

Este manual documenta los pasos técnicos completos para instalar, configurar, poblar con datos representativos, ejecutar en entorno local y desplegar en **AWS EC2** el Sistema de Gestión de Resultados (SGR). En cumplimiento estricto de las políticas de seguridad, **no se publican contraseñas, tokens ni llaves privadas reales**.

## 8.1 Requisitos del Sistema y Versiones Verificadas

| Componente Tecnológico | Versión Verificada | Función dentro de la Solución |
| :--- | :--- | :--- |
| **Sistema Operativo Servidor** | Ubuntu 26.04.1 LTS (`x86_64`) | Sistema operativo de la instancia productiva AWS EC2 |
| **Sistema Operativo Desarrollo** | Windows 10/11 o Linux | Entorno local de desarrollo y ejecución de pruebas |
| **Python** | `3.14.4` | Intérprete principal y aislamiento mediante `venv` |
| **Django** | `6.1.1` | Framework web MVT, ORM, sesiones y plantillas |
| **Django REST Framework** | `>= 3.15.0` | Construcción de endpoints API RESTful v1 (`/api/v1/`) |
| **djangorestframework-simplejwt** | `>= 5.3.0` | Emisión, validación y rotación de tokens JWT Bearer |
| **drf-spectacular** | `>= 0.27.0` | Generación y validación de esquema OpenAPI 3 / Swagger UI |
| **MySQL Server** | `8.4.13` (`InnoDB` / `utf8mb4`) | Motor relacional transaccional de producción |
| **mysqlclient** | `2.3.0` | Conector nativo C/Python de alto rendimiento hacia MySQL |
| **Nginx** | `1.24+` | Proxy inverso HTTP (puerto `80`) y despacho de `/static/` y `/media/` |
| **Pillow / openpyxl** | `13.0.0` / `3.1.5` | Validación de evidencias fotográficas y exportación Excel `.xlsx` |
| **Selenium WebDriver** | `4.x` + Google Chrome | Automatización de pruebas funcionales End-to-End en navegador |

## 8.2 Instalación Local, Dependencias y Variables de Entorno de Ejemplo
1. **Clonar el repositorio oficial y activar el entorno virtual:**

```bash
git clone https://github.com/iScreamyy6/Backend.git SGR-Municipalidad
cd SGR-Municipalidad

# En Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1

# En Linux / Ubuntu:
python3 -m venv venv
source venv/bin/activate
```

2. **Instalar las dependencias declaradas en `requirements.txt`:**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

*(Nota para sistemas Ubuntu/Debian: instalar previamente los paquetes de compilación del conector MySQL con `sudo apt install -y python3-dev default-libmysqlclient-dev build-essential pkg-config`).*

3. **Configurar el archivo `.env` a partir de `.env.example`:** crear un archivo `.env` en la raíz del proyecto reemplazando cada marcador `<...>` por valores propios del entorno (el archivo `.env.example` se incluye en la carpeta de entrega):

```env
SECRET_KEY=<REEMPLAZAR_POR_CLAVE_SECRETA_ALEATORIA_DE_50_CARACTERES>
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Motor de BD: usar "sqlite" para pruebas locales rápidas o "mysql" para motor relacional completo
DB_ENGINE=sqlite
DB_NAME=sgr_municipalidad
DB_USER=<USUARIO_MYSQL_APLICACION>
DB_PASSWORD=<CONTRASENA_SEGURA_MYSQL>
DB_HOST=127.0.0.1
DB_PORT=3306

# Configuración SMTP TLS para envío real de PIN de 6 dígitos (opcional en local)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=<CUENTA_CORREO_INSTITUCIONAL>
EMAIL_HOST_PASSWORD=<CLAVE_DE_APLICACION_SMTP>
DEFAULT_FROM_EMAIL=SGR La Serena <no-reply@laserena.cl>
```

*Nota: cuando no se definen credenciales SMTP en desarrollo local, `Municipalidad/settings.py` conmuta de manera segura a `console.EmailBackend`.*

## 8.3 Configuración de Base de Datos MySQL 8.4, Migraciones y Carga de Datos
1. **Crear el esquema y usuario de aplicación en MySQL 8.4 (`mysql -u root -p`):**

```sql
CREATE DATABASE IF NOT EXISTS sgr_municipalidad
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS '<USUARIO_MYSQL_APLICACION>'@'127.0.0.1'
  IDENTIFIED BY '<CONTRASENA_SEGURA_MYSQL>';

GRANT ALL PRIVILEGES ON sgr_municipalidad.*
  TO '<USUARIO_MYSQL_APLICACION>'@'127.0.0.1';

FLUSH PRIVILEGES;
```

2. **Verificar integridad del proyecto y ejecutar migraciones ORM (creación de las 21 tablas):**

```bash
python manage.py check
python manage.py migrate
```

3. **Cargar catálogos maestros, datos ficticios representativos y superusuario administrativo:**

```bash
# Poblar las 4 delegaciones, 8 roles, 3 grupos RBAC, territorios, juntas, vecinos y metas representativas
python manage.py poblar_datos

# Opcional: restablecer el conjunto canónico limpio (24 gestiones, 13 compromisos en Tubo, 16 metas trimestrales)
python poblar_datos_limpios.py

# Opcional: normalizar registros existentes asegurando nombres municipales verosímiles
python migrar_datos_presentacion.py

# Crear cuenta administrativa propia de forma interactiva (sin almacenar claves en código)
python manage.py createsuperuser
```

4. **Ejecutar el servidor local y correr las validaciones automatizadas:**

```bash
python manage.py runserver 127.0.0.1:8000
python manage.py spectacular --validate --file schema_check.yml
python manage.py test test_api
python test_suite.py
```

En entorno local la aplicación queda disponible en `http://127.0.0.1:8000/login/`.

## 8.4 Despliegue Productivo en AWS EC2 y Comprobación Operativa
1. **Preparación de la instancia Ubuntu 26.04.1 LTS en AWS EC2:**
   - **Reglas de Security Group:** habilitar puerto `80/TCP` (HTTP público hacia Nginx) y puerto `22/TCP` (administración SSH autenticada exclusivamente con llave `<LLAVE_PRIVADA>.pem`). El puerto `3306` de MySQL y el puerto interno `8000` permanecen cerrados al exterior (`127.0.0.1`).
   - **Instalación y recolección de estáticos en `/home/ubuntu/SGR-Municipalidad`:**

```bash
sudo apt update && sudo apt install -y python3-venv python3-dev default-libmysqlclient-dev build-essential pkg-config mysql-server nginx
cd /home/ubuntu/SGR-Municipalidad
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
./venv/bin/python manage.py migrate
./venv/bin/python manage.py collectstatic --noinput
```

2. **Configuración del servicio `systemd` (`/etc/systemd/system/sgr-django.service`):**

```ini
[Unit]
Description=SGR Municipalidad Django Server
After=network.target mysql.service

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/SGR-Municipalidad
EnvironmentFile=/home/ubuntu/SGR-Municipalidad/.env
ExecStart=/home/ubuntu/SGR-Municipalidad/venv/bin/python manage.py runserver 127.0.0.1:8000
Restart=always
RestartSec=5
StandardOutput=append:/home/ubuntu/django.log
StandardError=append:/home/ubuntu/django.log

[Install]
WantedBy=multi-user.target
```

```bash
sudo chmod 600 /home/ubuntu/SGR-Municipalidad/.env
sudo systemctl daemon-reload
sudo systemctl enable --now sgr-django
```

3. **Configuración de Nginx como Proxy Inverso (`/etc/nginx/sites-enabled/default`):**

```nginx
server {
    listen 80 default_server;
    server_name _;

    location /static/ {
        alias /home/ubuntu/SGR-Municipalidad/staticfiles/;
    }

    location /media/ {
        alias /home/ubuntu/SGR-Municipalidad/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

```bash
sudo nginx -t && sudo systemctl reload nginx
```

4. **URLs oficiales de acceso y comprobación de que el sistema está operativo:**
   - **Acceso principal a la aplicación web:** `http://3.213.246.194/` (Inicio de sesión: `http://3.213.246.194/login/`)
   - **Documentación interactiva API REST (Swagger UI):** `http://3.213.246.194/api/docs/`
   - **Prototipo de Wireframes Interactivos:** `http://3.213.246.194/wireframes/`

   *(Nota operativa AWS Academy: si tras reiniciar el laboratorio Learner Lab cambia la IPv4 pública asignada a la instancia EC2, actualizar `ALLOWED_HOSTS` en `.env` y verificar con los mismos comandos sobre la IP activa).*

```bash
sudo systemctl is-active sgr-django nginx mysql
curl -s -o /dev/null -w "Login HTTP: %{http_code}\n" http://3.213.246.194/login/       # Esperado: 200
curl -s -o /dev/null -w "Swagger HTTP: %{http_code}\n" http://3.213.246.194/api/docs/  # Esperado: 200
curl -s -o /dev/null -w "Kanban Redirect: %{http_code}\n" http://3.213.246.194/agenda/ # Esperado: 302 -> /agenda/resumen/
```

[[PAGEBREAK]]

# 9. PLAN Y RESULTADOS DE PRUEBAS

## 9.1 Estrategia y Categorías del Plan de Pruebas
El plan de calidad combina pruebas automatizadas de **Caja Blanca / Integración (`test_suite.py`)**, **API REST y Seguridad (`test_api.py`)**, **End-to-End en navegador real (`test_selenium.py` con Google Chrome)** y verificaciones de despliegue sobre **AWS EC2**:

| Categoría Evaluada | Alcance Técnico y Funcional Cubierto | Herramienta / Mecanismo |
| :--- | :--- | :--- |
| **1. Funcionales Integrales (E2E Backend)** | Login/Logout, 9 Mantenedores CRUD + exportación `.xlsx`, Atenciones, Ficha Social, Gestión unificada con evidencia simultánea, Kanban de 5 estados, Semáforo y Mis Metas. | `test_suite.py` (17 bloques automatizados) |
| **2. Navegador Real (UI / DOM / JS)** | Renderizado real en Chrome, bloqueo RBAC visual, activación de `#toggleTubo`, sincronización de tarjetas Kanban, alertas `SweetAlert2` y adaptación móvil `390×844`. | `test_selenium.py` (`SEL-01` a `SEL-06`) |
| **3. Seguridad, RBAC y Ley N° 19.628** | Bloqueo sin sesión (`302`/`401`), restricción de mantenedores y dictámenes (`403`/`302`), aislamiento por delegación, anti-BOLA y ocultamiento de datos sensibles. | `test_suite.py`, `test_api.py`, `SEL-01/02` |
| **4. Recuperación de Contraseña** | Emisión de PIN de 6 dígitos, rechazo de PIN inválido, límite de 3 intentos, validación de token `HMAC-SHA256` e invalidación tras consumo único. | `test_suite.py` y Bloque `B4` |
| **5. Reglas Matemáticas y Casos de Borde** | Bloqueo ante ponderación acumulada `> 100%`, meta `<= 0`, período inactivo, evidencia cualitativa con avance `0`, rechazo de observación vacía y RUT enmascarado. | `test_suite.py`, `test_api.py` |
| **6. Integridad e Idempotencia de BD** | Comparación estricta `BASELINE_SNAPSHOT == FINAL_SNAPSHOT` sobre los **21 modelos** tras crear, mutar y limpiar registros de prueba (`0` datos basura). | `test_suite.py`, `test_selenium.py` |
| **7. Contrato OpenAPI y Disponibilidad Cloud** | Validación formal de esquema OpenAPI 3.0 sin advertencias y sondas HTTP sobre Nginx/Django en AWS EC2 (`200` y `302`). | `spectacular --validate`, `curl` |

## 9.2 Resultados Ejecutados y Comparación Esperado vs Obtenido

| Batería / Verificación Ejecutada | Alcance | Resultado Esperado | Resultado Obtenido | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **`python manage.py check`** | Configuración, modelos y URLs | `0` errores / `0` advertencias | `System check identified no issues (0 silenced)` | **Aprobado** |
| **`spectacular --validate`** | Contrato OpenAPI 3 / Swagger | Código de salida `0` | Exit code `0` sin errores ni warnings | **Aprobado** |
| **`manage.py test test_api`** | 6 suites REST, JWT, BOLA y PII | `Ran 6 tests — OK` | `Ran 6 tests in 25.787s — OK` | **Aprobado** |
| **`python test_suite.py`** | Flujo completo Web + 21 modelos | 100% pass y `21/21` limpios | 100% pass; `21/21` modelos en `OK - LIMPIO` | **Aprobado** |
| **`python test_selenium.py`** | 6 flujos E2E en Chrome real | `6/6` aprobados y BD limpia | `6/6` aprobados en `48.83 s` (`[OK - LIMPIO]`) | **Aprobado** |
| **Auditoría de Datos Municipales** | Nombres verosímiles sin relleno | `0` nombres ficticios inválidos | `0` coincidencias inválidas en BD y plantillas | **Aprobado** |
| **Sonda HTTP Producción AWS EC2** | `/login/` y `/agenda/` vía Nginx | `200` y `302 -> /agenda/resumen/` | `HTTP 200` y `HTTP 302` verificados en instancia activa | **Aprobado** |

**Validación numérica de reglas críticas de negocio:**

| Regla Crítica Evaluada | Entrada Aplicada | Esperado | Obtenido | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **Acreditación Cuantitativa Aprobada** | Dictaminar `Aprobada` en gestión `Cuantitativa` | `avance_actual`: `0 -> 1` | `0 -> 1` persistido en BD | **Aprobado** |
| **No Ponderación de Gestión Cualitativa** | Dictaminar `Aprobada` en gestión `Cualitativa` | `avance_actual` permanece en `0` | `0` confirmado (sin inflar meta) | **Aprobado** |
| **Tope Trimestral de Ponderaciones** | Asignar meta cuya suma supere `100.00%` | Rechazo de validación sin guardar | Bloqueo efectivo verificado | **Aprobado** |
| **Sincronización Bidireccional 5 Estados** | Transicionar `Ingresado`..`Realizado` en Web y Kanban | Paridad exacta 1-a-1 en ambos modelos | `5/5` pares sincronizados ida y vuelta | **Aprobado** |
| **Ocultamiento y Preservación PII en API** | `GET` y `PATCH` por operador `mrojas` en `/api/v1/vecinos/` | Sin `rut/direccion/telefono`; BD intacta | Campos ocultos en JSON y preservados en BD | **Aprobado** |

## 9.3 Diferencias Detectadas, Correcciones y Resultados al Repetir las Pruebas

| ID | Diferencia / Defecto Detectado | Causa Raíz Identificada | Corrección Aplicada en Código | Repetición Final |
| :--- | :--- | :--- | :--- | :---: |
| **DEF-01** | Mensaje de error al crear una gestión adjuntando evidencia fotográfica en el mismo paso. | Procesamiento desacoplado del archivo multimedia respecto del guardado de `Actividad`. | Unificación transaccional en `formulario_actividad` (`commit 833273e`). | **Aprobado** |
| **DEF-02** | Al rechazar una evidencia válida se desplegaba el modal rojo `"Error en Operación"` pese a guardarse el rechazo. | Uso de `messages.error()` en `detalle_evidencia`, lo que disparaba el modal genérico de fallo crítico en `base.html`. | Reemplazo por `messages.warning()` para dictámenes de rechazo/subsanación (`833273e`). | **Aprobado** |
| **DEF-03** | Desfase entre estados de Gestiones (`3`) y columnas del Kanban (`5`), impidiendo reflejar todas las etapas. | `Actividad.estado` carecía de los estados `Ingresado` y `Atrasado` y faltaba propagación al editar. | Migraciones `actividades.0011` y `agenda.0005` con sincronización 1-a-1 de 5 estados (`f44901b`). | **Aprobado** |
| **DEF-04** | Lista tabular en `/agenda/` duplicaba exactamente el filtro `/actividades/?filtro=tubo`. | Vista heredada `lista_compromisos` mantenida en paralelo al Libro General filtrado. | Eliminación de lista redundante y redirección `302` de `/agenda/` a `/agenda/resumen/` (`14efec4`). | **Aprobado** |
| **DEF-05** | Perfiles con mínimos privilegios visualizaban datos personales de vecinos en CRUD/API o requerían bloqueo anti-BOLA. | Serializador único sin distinción de rol operativo ni preservación en `PATCH`. | Serializadores `*Admin` vs `*Operador` y validación territorial BOLA (`620d3db`, `2c092e8`). | **Aprobado** |
| **DEF-06** | Saturación de memoria en AWS EC2 (`951 MiB` RAM, `0 B` swap) al ejecutar suites pesadas dentro del host productivo. | Concurrencia del servicio web activo junto al runner completo en micro-instancia sin swap. | Ejecución de suites pesadas sobre el mismo commit en entorno local/staging y sondas HTTP ligeras en EC2. | **Aprobado** |

## 9.4 Distinción entre Pruebas Aprobadas, Fallidas y No Ejecutadas
- **Pruebas Aprobadas en la versión final:** 100% de los casos funcionales, de seguridad, base de datos, API REST y Selenium (`manage.py check`, `spectacular --validate`, `test_api.py` `6/6`, `test_suite.py` `17` bloques / `21` modelos limpios, `test_selenium.py` `6/6` y bloques manuales `B4..B14`).
- **Pruebas Fallidas abiertas:** **`0` pruebas fallidas pendientes**. Los 6 defectos históricos (`DEF-01` a `DEF-06`) corresponden a fallas detectadas en iteraciones previas que fueron corregidas y superaron satisfactoriamente su repetición de regresión.
- **Pruebas No Ejecutadas en el cierre final (con justificación técnica):**
  1. *Prueba de estrés concurrente ApacheBench (`ab`) sobre la nueva instancia EC2:* no re-ejecutada deliberadamente sobre la micro-instancia de `951 MiB` RAM sin swap tras diagnosticar `DEF-06`, resguardando la estabilidad del servidor para la demostración en vivo (contando con la línea base histórica aprobada `E-01..E-03` con `0%` de error).
  2. *Ejecución directa de `test_suite.py` dentro del servidor AWS EC2 en vivo:* omitida por la misma restricción de memoria física de la micro-instancia, ejecutándose íntegramente sobre la misma versión de código antes del despliegue.
  3. *Despacho interactivo hacia buzón SMTP externo desde entorno local sin credenciales:* en máquinas locales sin variables `EMAIL_HOST_PASSWORD` activas se valida el flujo completo de PIN y token `HMAC-SHA256` mediante `console.EmailBackend`.

[[PAGEBREAK]]

# 10. CONCLUSIONES, RECOMENDACIONES Y PLAN DE MANTENCIÓN

## 10.1 Grado de Cumplimiento y Limitaciones Conocidas
El **Sistema de Gestión de Resultados (SGR)** cumple de forma sólida y verificable el objetivo planteado para la Ilustre Municipalidad de La Serena: integra en una sola plataforma en la nube a las cuatro delegaciones municipales, sincroniza sin duplicidades el Libro de Gestiones con el Tablero Kanban de 5 estados, condiciona el avance del Semáforo y de **Mis Metas** a evidencias aprobadas por supervisión, y protege los datos personales sensibles de los vecinos conforme a la **Ley N° 19.628**.

A partir de los resultados de las pruebas se documentan con transparencia tres **limitaciones conocidas** de la versión actual:
1. **Acceso por IP pública HTTP sin dominio municipal HTTPS:** al operar en laboratorio AWS Academy sin dominio `.laserena.cl` delegado, el tráfico utiliza puerto `80` en lugar de certificado TLS en puerto `443`.
2. **Memoria RAM acotada en micro-instancia (`951 MiB` sin SWAP):** suficiente para la operación web concurrente normal, pero sensible si se ejecutan procesos pesados de testing dentro del mismo servidor.
3. **Adjuntos restringidos a formatos de imagen (`Pillow`) y alertas Kanban solo en interfaz web:** los informes extensos en PDF multipágina (`RF-06`) y las notificaciones automáticas por correo al mover tarjetas Kanban (`RF-10`) quedan proyectados para la siguiente iteración evolutiva.

## 10.2 Mejoras Propuestas a partir de los Resultados de las Pruebas

| Prioridad | Recomendación Técnica Concreta | Beneficio Operativo Directo | Plazo Sugerido |
| :---: | :--- | :--- | :---: |
| **1 (Inmediata)** | Habilitar archivo **SWAP de `2 GB`** y servidor WSGI **Gunicorn** en Ubuntu AWS EC2 | Elimina riesgos de falta de memoria ante picos de carga o tareas administrativas | **Mes 1** |
| **2 (Alta)** | Vincular subdominio institucional y certificado **HTTPS/TLS (`Let's Encrypt`)** en Nginx | Cifra extremo a extremo credenciales de sesión, formularios y tokens JWT | **Mes 1** |
| **3 (Media)** | Extender el validador de respaldos para admitir **documentos PDF multipágina (`<= 5 MB`)** | Permite adjuntar actas vecinales e informes socioeconómicos completos en Ficha Social | **Meses 2–3** |
| **4 (Media)** | Incorporar **paginación por trimestre en Kanban** y avisos programados por correo (`48 h` antes de vencer) | Mantiene fluidez visual sobre `200+` tarjetas históricas y previene atrasos territoriales | **Meses 3–4** |

## 10.3 Propuesta de Plan de Mantención Proactivo (`ISO/IEC 14764`): Gobernanza, Roles y Herramientas
Para garantizar la sostenibilidad, vigencia tecnológica y evolución continua del SGR en el tiempo, se establece un **Plan de Mantención Proactivo** basado en la norma **ISO/IEC 14764** (*Preventivo, Correctivo, Perfectivo y Adaptativo*), controles **ISO/IEC 27001** y gestión de incidentes **ITIL**:

| Rol de Mantención | Responsable Designado | Responsabilidades Permanentes | Modalidad |
| :--- | :--- | :--- | :--- |
| **Administrador de Infraestructura, BD y Seguridad** | **Emanuel Román Serón** (o Contraparte TI Municipal) | Monitoreo de AWS EC2, Nginx y `sgr-django.service`, respaldos automáticos MySQL, parches Ubuntu LTS, gestión SSL/TLS y custodia de secretos `.env`. | Guardia `P1`/`P2` + ventana mensual programada |
| **Especialista Aplicativo y Soporte Funcional** | **Benjamín Antipa** | Ajustes de interfaz responsiva, mejoras de usabilidad en formularios/Kanban, plantillas de exportación Excel y soporte funcional a delegaciones. | Atención `P2`/`P3` + ciclo evolutivo trimestral |
| **Analista QA, Integridad de Datos y Regresión** | **Álvaro Obregón** | Ejecución obligatoria de `test_suite.py`, `test_api.py` y `test_selenium.py` previa a despliegues, auditoría de las 21 tablas MySQL y apertura/cierre de trimestres SGR. | Certificación por despliegue + revisión trimestral |

**Herramientas operativas definidas:** **Git + GitHub** (`iScreamyy6/Backend` con ramas `fix/*` y `feat/*`), **`systemd` + Nginx + `journalctl`** (reinicio automático `Restart=always` y trazabilidad de logs), **`mysqldump` + `cron`** (respaldos comprimidos `.sql.gz` y copia de `/media/evidencias/`), **baterías automatizadas Python/Selenium + `spectacular --validate`** (control de regresión con `0` residuos) y sondas **`curl` + `free -m` / `df -h`** (umbral preventivo al `80%` de uso).

## 10.4 Cronograma Proactivo de Mantenimiento y Acuerdos de Nivel de Servicio (SLA)

| Frecuencia | Tipo ISO 14764 | Actividades Programadas | Responsable | Verificación / Entregable |
| :--- | :--- | :--- | :--- | :--- |
| **Diaria (`02:00 AM`)** | Preventivo | Respaldo automático comprimido de `sgr_municipalidad` (`mysqldump`) y sonda HTTP sobre `/login/` (`200`). | Admin Infraestructura (`cron`) | Respaldo `.sql.gz` fechado y registro de disponibilidad. |
| **Semanal (Viernes)** | Preventivo | Inspección de logs en `journalctl` y Nginx, control de disco/RAM y sincronización externa de `/media/evidencias/`. | Admin Infraestructura + Soporte | Bitácora semanal sin errores `5xx` ni saturación de disco. |
| **Mensual (1er lunes)** | Preventivo / Adaptativo | Parches de seguridad Ubuntu, revisión de librerías (`pip list --outdated`), depuración de cuentas por delegación y **simulacro real de restauración de BD**. | Admin Infraestructura + Analista QA | Acta de restauración verificada en entorno de pruebas. |
| **Trimestral** | Perfectivo / Preventivo | Apertura de nuevo período trimestral en `resultados`, optimización `ANALYZE TABLE` en MySQL y corrida completa de suites automatizadas. | Equipo Completo (3 roles) | `test_suite`, `test_api` y `test_selenium` al `100% OK`. |
| **Anual** | Adaptativo / Seguridad | Auditoría de privacidad **Ley N° 19.628** e **ISO 27001**, rotación de `SECRET_KEY` y claves SMTP/BD, renovación SSL y dimensionamiento cloud. | Admin Infraestructura + Jefatura TI | Informe anual de seguridad y capacidad. |

**Matriz de atención correctiva y Acuerdos de Nivel de Servicio (SLA):**
- **`P1 — Crítica`** *(caída general del portal, desconexión MySQL o incidente de seguridad)*: respuesta `<= 15 min`, resolución `<= 2 horas` (rollback inmediato al último commit estable o restauración desde respaldo diario).
- **`P2 — Alta`** *(falla en módulo medular sin caída total: Kanban, Bandeja de Evidencias o cálculo de Mis Metas)*: respuesta `<= 1 hora`, resolución `<= 8 horas hábiles` (parche en rama `fix/*` certificado por suite de regresión).
- **`P3 — Media`** *(desajuste menor en filtro secundario, vista móvil o formato Excel con alternativa operativa)*: respuesta `<= 4 horas`, resolución `<= 48 horas hábiles`.
- **`P4 — Baja / Evolutiva`** *(nuevos catálogos, mejoras visuales o reportes adicionales)*: respuesta `<= 1 día hábil`, incorporación planificada en el siguiente ciclo trimestral.

## 10.5 Hoja de Ruta de Actualizaciones, Optimizaciones y Escalabilidad
1. **Etapa 1 — Endurecimiento Productivo (Mes 1):** configuración de `2 GB` de memoria SWAP, paso a Gunicorn, subdominio oficial `.laserena.cl` con HTTPS/TLS (`Let's Encrypt`) y copia automática de respaldos fuera de la instancia EC2.
2. **Etapa 2 — Evolución Funcional (Meses 2 a 4):** soporte de adjuntos PDF multipágina en Ficha Social (`RF-06`), paginación dinámica en Kanban histórico y alertas automáticas por correo ante vencimientos próximos (`RF-10`).
3. **Etapa 3 — Escalabilidad Comunal (Meses 5 a 12):** separación de base de datos hacia **Amazon RDS MySQL**, almacenamiento privado de evidencias en **Amazon S3** con URLs firmadas e integración de nuevas direcciones municipales (DIDECO, SECPLAN, Inspección) mediante la API REST v1 ya construida.

[[PAGEBREAK]]

# 11. ANEXOS

## 11.1 Anexo A: Matriz de Trazabilidad Completa

| Req. | Caso(s) de Uso | Módulo / Ruta Implementada | Prueba Automatizada / Evidencia Asociada | Estado Final |
| :--- | :--- | :--- | :--- | :---: |
| **`RF-01`** | `CU-01`, `CU-02` | `Municipalidad` (`/login/`, `/recuperar/*`) | `test_suite.py` (Login, PIN 6D, Token HMAC) + `SEL-01` + Figuras 1 y 14 | **Completo / Aprobado** |
| **`RF-02`** | `CU-03`, `CU-11` | `organizacion`, `context_processors.py` | `test_suite.py` (RBAC, aislamiento territorial) + `SEL-02` + Figura 13 | **Completo / Aprobado** |
| **`RF-03`** | `CU-04` | `views_mantenedores.py` (`/mantenedores/*`) | `test_suite.py` (9 CRUDs + Módulo 11 + `.xlsx`) + Bloque `B6` + Figura 15 | **Completo / Aprobado** |
| **`RF-04`** | `CU-05` | `actividades` (`/actividades/api/buscar-vecino/`) | `test_suite.py` + `test_api.py` (cascada AJAX y autocompletado RUT) | **Completo / Aprobado** |
| **`RF-05`** | `CU-07` | `actividades` + `agenda` (`/agenda/resumen/`) | `test_suite.py` + `SEL-03`, `SEL-04`, `SEL-05` (5 estados 1-a-1) + Figura 4 | **Completo / Aprobado** |
| **`RF-06`** | `CU-06` | `actividades` (`/actividades/social/nueva/`) | `test_suite.py` (Ficha social multi-etapa con respaldo imagen) | **Parcial (Imagen OK)** |
| **`RF-07`** | `CU-09` | `resultados` (`/resultados/`, `/`) | `test_suite.py` (tope `<= 100%`, Semáforo y Mis Metas) + `SEL-02` + Figuras 17 y 19 | **Completo / Aprobado** |
| **`RF-08`** | `CU-08` | `actividades` (`/actividades/evidencias/`) | `test_suite.py` (carga simultánea, aprobación, rechazo `warning`) + Figuras 18 y 20 | **Completo / Aprobado** |
| **`RF-09`** | `CU-10` | `api` (`/api/token/`, `/api/v1/*`, `/api/docs/`) | `test_api.py` (`6/6 OK`) + `spectacular --validate` + `SEL-06` + Figura 22 | **Completo / Aprobado** |
| **`RF-10`** | `CU-07`, `CU-08` | `templates/base.html`, `agenda` | `SEL-04` (confirmaciones `SweetAlert2` y columna `Atrasadas`) | **Parcial (Web OK)** |
| **`RNF-01..03`** | Transversal | `settings.py`, MySQL 8.4 (21 tablas), UI `#AD0000` | `test_suite.py` (`21/21` limpios) + `SEL-06` (`390×844` / `1440×900`) + Figura 12 | **Completo / Aprobado** |
| **`RNF-04`** | Despliegue Cloud | AWS EC2 Ubuntu + `systemd` + Nginx puerto `80` | Sonda `curl` HTTP `200`/`302` (HTTPS y SWAP programados en Etapa 1 Mantención) | **Operativo HTTP / SSL Pendiente** |

## 11.2 Anexo B: Bitácora Consolidada de Pruebas Ejecutadas

| Código / Bloque | Tipo de Prueba | Descripción del Caso / Batería Ejecutada | Resultado Obtenido | Estado |
| :--- | :--- | :--- | :--- | :---: |
| **`B4` (`CP-01..06`)** | Funcional / Seguridad | Login por perfil, rechazo de clave inválida, bloqueo sin sesión, logout, PIN 6D y límite 3 intentos. | `6/6` casos conformes | **Aprobado** |
| **`B5` (`CP-07..12`)** | RBAC / Delegación | Sincronización de 8 roles con 3 grupos Django, dashboards por rol y aislamiento territorial. | `6/6` casos conformes | **Aprobado** |
| **`B6` (`CP-13..18`)** | Mantenedores CRUD | Creación, edición, búsqueda, bloqueo referencial `RESTRICT`, RUT Módulo 11 y descarga `.xlsx`. | `6/6` casos conformes | **Aprobado** |
| **`B8` (`CP-19..24`)** | Operación Ciudadana | Registro `ATC/GES/SOC`, autocompletado RUT AJAX, ficha social y derivación inicial al Tubo. | `6/6` casos conformes | **Aprobado** |
| **`B13–B14` (`CP-25..32`)** | UX y Kanban | Filtros multicriterio, alertas `SweetAlert2`, flujo `TUB` y detección automática de atrasos. | `8/8` casos conformes | **Aprobado** |
| **`API-01..06` (`test_api.py`)** | API REST / Ley 19.628 | Obtención/rotación JWT, bloqueo `401`, `403` operador en POST maestro, ocultamiento PII en `GET/PATCH`, anti-BOLA y Swagger. | `6/6 OK` (`25.79 s`) | **Aprobado** |
| **`SEL-01` (`test_selenium.py`)** | E2E Chrome | Rechazo de credencial inválida en `/login/` e ingreso Administrador verificando menú `Mantenedores CRUD`. | Conforme (`21.71 s`) | **Aprobado** |
| **`SEL-02` (`test_selenium.py`)** | E2E Chrome / RBAC | Redirección sin cookie; login operador `mrojas` (`Matías Rojas`), bloqueo a mantenedor Usuarios y vista `Mis Metas`. | Conforme (`4.09 s`) | **Aprobado** |
| **`SEL-03` (`test_selenium.py`)** | E2E Chrome / BD | Creación en formulario real de Gestión + activación `#toggleTubo`, persistiendo `GES` y `TUB` sincronizados. | Conforme (`8.11 s`) | **Aprobado** |
| **`SEL-04` (`test_selenium.py`)** | E2E Chrome / Kanban | Verificación de las 5 columnas Kanban, ausencia de lista duplicada y transición bidireccional a `ATRASADO` y `REALIZADO`. | Conforme (`4.13 s`) | **Aprobado** |
| **`SEL-05` (`test_selenium.py`)** | E2E Chrome / Filtro | Verificación de redirect `/agenda/ -> /agenda/resumen/` y presencia del folio sincronizado en `/actividades/?filtro=tubo`. | Conforme (`2.08 s`) | **Aprobado** |
| **`SEL-06` (`test_selenium.py`)** | E2E Responsivo / API | Renderizado sin errores en viewport móvil (`390×844`) sobre Dashboard, Gestiones y Kanban + carga de `/api/docs/`. | Conforme (`5.40 s`) | **Aprobado** |
| **`SUITE-E2E` (`test_suite.py`)** | Integración + Idempotencia | 17 bloques integrales (evidencia simultánea, rechazo `warning`, tope `100%`, 5 estados) y auditoría final de los 21 modelos. | `21/21 OK - LIMPIO` | **Aprobado** |

## 11.3 Anexo C: Evidencias Complementarias y Enlaces Oficiales
- **Repositorio Oficial del Proyecto (Código Fuente, Migraciones y Suites de Prueba):** `https://github.com/iScreamyy6/Backend`
- **URL Oficial del Sistema en AWS EC2:** `http://3.213.246.194/` (`http://3.213.246.194/login/`)
- **Documentación Interactiva API REST (OpenAPI 3 / Swagger UI):** `http://3.213.246.194/api/docs/`
- **Wireframes Interactivos de Referencia:** `http://3.213.246.194/wireframes/`
- **Plantilla Segura de Variables de Entorno:** archivo `.env.example` adjunto en el repositorio y carpeta del proyecto (sin claves ni credenciales reales).
