# 1. OBJETIVO Y ALCANCE DEL PLAN DE PRUEBAS

## 1.1 Objetivo del Plan de Pruebas
Definir la estrategia formal, recursos, cronograma, casos de prueba, criterios de aceptación y bitácora de resultados para validar integralmente el prototipo funcional **Sistema de Gestión de Resultados (SGR)** desarrollado en **Proyecto Integrado** para la Ilustre Municipalidad de La Serena, asegurando el cumplimiento de los requerimientos funcionales (`RF-01`..`RF-10`), no funcionales (`RNF-01`..`RNF-05`), normas de calidad de software y controles de seguridad alineados con **ISO/IEC 27000** y **OWASP Top 10**, integrando tanto el plan de pruebas manual/integración existente del proyecto como la nueva batería automatizada End-to-End en navegador real mediante **Selenium WebDriver**.

## 1.2 Alcance del Plan de Pruebas

| Categoría | Elementos Incluidos / Excluidos |
| :--- | :--- |
| **Componentes a Probar (Dentro del Alcance)** | **1) Funcionalidades principales del sistema web:** autenticación dual, recuperación de contraseña (PIN 6D + token HMAC), 9 mantenedores CRUD + exportación Excel, atención ciudadana con cascada AJAX, ficha social, registro unificado con evidencia simultánea, tablero Kanban de 5 estados sincronizados 1-a-1, bandeja de evidencias, Semáforo y **Mis Metas**. **2) Integración con APIs y Bases de Datos:** endpoints REST v1 (`/api/v1/*`), JWT (`/api/token/`), OpenAPI 3 / Swagger UI (`/api/docs/`), serializadores diferenciados (Ley 19.628), integridad referencial en 21 tablas e idempotencia. **3) Interfaz de Usuario y Experiencia (UI/UX):** flujo real en navegador Chrome mediante **Selenium WebDriver**, alertas SweetAlert2, validaciones DOM y compatibilidad responsiva (`1440×900` escritorio y `390×844` móvil). |
| **Componentes No a Probar (Fuera del Alcance)** | **1)** Infraestructura física/virtual gestionada internamente por Amazon Web Services. **2)** Servicios externos de terceros no controlados por el equipo (disponibilidad interna de servidores SMTP de Google o navegadores obsoletos fuera de Chrome/Edge actuales). **3)** Módulos externos futuros no contemplados en esta entrega (firma electrónica avanzada o pasarela de pagos). |

[[PAGEBREAK]]

# 2. ESTRATEGIA DE PRUEBAS Y JUSTIFICACIÓN TÉCNICA

## 2.1 Selección de Tipos de Prueba y Justificación Técnica
Con base en la arquitectura **Django 6.1.1 (MVT) + DRF/SimpleJWT + MySQL 8.4.13** del sistema desarrollado en **Proyecto Integrado**, y siguiendo las instrucciones de la asignatura, se seleccionaron siete tipos de prueba complementarios (superando ampliamente el mínimo de 2 exigido por la guía) combinando **Caja Negra**, **Caja Blanca**, **Caja Gris** y **Pruebas Automatizadas**:

| Tipo de Prueba Seleccionado | Enfoque | Herramienta Aplicada | Justificación Técnica de la Elección |
| :--- | :--- | :--- | :--- |
| **1. Pruebas Unitarias (Automatizadas)** | Caja Blanca | `manage.py check`, `test_suite.py` y `test_api.py` | Validan de forma aislada componentes críticos antes de su integración HTTP: validación de RUT chileno (`validar_formato_rut`), supresión/preservación de PII en `api/serializers.py`, cálculo con tope `<= 100%` en `MetaFuncionario` y mapeo 1-a-1 de los 5 estados. |
| **2. Pruebas de Integración (Automatizadas)** | Caja Blanca / Gris | **Django Test Client (`test_suite.py`)** | El SGR acopla formularios multipart, transacciones atómicas y claves foráneas MySQL en 21 tablas. Solo probando la interacción directa entre vistas, ORM y base de datos se certifica persistencia real e idempotencia (`BASELINE == FINAL`). |
| **3. Pruebas Funcionales E2E en Navegador (Automatizadas)** | Caja Negra | **Selenium WebDriver (`test_selenium.py`) + Chrome** | La aplicación depende de lógica JavaScript en navegador (`#toggleTubo`, cascadas AJAX, modales SweetAlert2 y tarjetas Kanban) que un cliente HTTP sin motor DOM no ejecuta; Selenium valida el flujo exacto del usuario final sin acoplarse al código interno. |
| **4. Pruebas de API REST y Contrato OpenAPI (Automatizadas)** | Caja Negra / Contrato | **`test_api.py` (`APITestCase`) + `spectacular --validate`** | El SGR expone endpoints REST JSON con JWT stateless; estas pruebas certifican códigos HTTP (`200`, `201`, `204`, `400`, `401`, `403`, `409`), rotación de tokens, throttling y validez estricta del esquema OpenAPI 3. |
| **5. Pruebas de Regresión (Automatizadas)** | Caja Negra + Blanca | **`test_suite.py` + `test_api.py` + `test_selenium.py`** | Tras corregir defectos críticos de entregas previas (evidencia simultánea, alerta al rechazar evidencia, Kanban de 5 estados, retiro de lista redundante), la automatización repetible certifica en minutos que los cambios no rompen módulos previos. |
| **6. Pruebas de Seguridad (ISO/IEC 27000 y OWASP)** | Caja Gris | **`test_suite.py`, `test_api.py` y Selenium (`SEL-01`/`SEL-02`)** | Al almacenar datos personales sensibles (RUT, domicilio, fichas FIBE), el enfoque Caja Gris combina inspección interna RBAC/serializadores con ataques simulados (`401`/`403`, anti-BOLA territorial y expiración de tokens HMAC). |
| **7. Pruebas de Compatibilidad y Rendimiento** | Caja Negra | **Selenium (viewports) + ApacheBench (`ab`) histórico** | Los funcionarios consultan el sistema desde oficina (`1440×900`) y terreno en smartphone (`390×844`); evaluar ambos viewports junto a latencia bajo concurrencia garantiza operatividad continua en AWS EC2. |

## 2.2 Criterio de Combinación (Caja Negra, Caja Blanca y Automatización)
- **Por qué Caja Blanca + Caja Negra:** La Caja Blanca (`test_suite.py` / `test_api.py`) asegura cobertura estructural de permisos, reglas de negocio ORM, sanitización SQL y restauración exacta de los 21 modelos; la Caja Negra (`test_selenium.py` + `Plan_Pruebas_Manual_SGR.md`) valida experiencia real, renderizado DOM y reglas visibles para el ciudadano y funcionario.
- **Por qué Pruebas Automatizadas sobre Testing Puramente Manual:** El proyecto integra tres módulos críticos acoplados (`organizacion`, `actividades`, `agenda`, `resultados` y `api`). Automatizar las pruebas con Python/Selenium permite validar 100% de regresión después de cada ajuste en código sin depender de verificaciones manuales propensas a omisiones.
- **Exclusiones justificadas:** No se aplicaron pasarelas de pago ni pruebas formales de accesibilidad asistiva (lectores de pantalla) por estar fuera del alcance funcional de este prototipo municipal.

[[PAGEBREAK]]

# 3. RECURSOS, CRONOGRAMA POR SPRINTS Y DEFINICIÓN DE ÉXITO

## 3.1 Equipo y Recursos de Prueba

Conforme a las instrucciones de la actividad grupal de 3 integrantes, se designa formalmente a **Emanuel Román Serón** como **Representante del Grupo e interlocutor válido ante el académico Francisco Gariel Caiceo León** para toda coordinación, validación y entrega del plan de pruebas.

| Rol en Pruebas | Integrante Responsable | Responsabilidades Asignadas |
| :--- | :--- | :--- |
| **Representante del Grupo e Interlocutor Válido / Lead QA & Seguridad** | Emanuel Román Serón | Interlocución oficial con el docente, diseño de arquitectura de pruebas, seguridad RBAC/ISO 27000, API (`test_api.py`), automatización Selenium y corrección en backend. |
| **Tester UI / Compatibilidad y UAT** | Benjamín Antipa | Validación visual de plantillas, pruebas manuales de flujos en navegador (`Plan_Pruebas_Manual_SGR.md`) y verificación responsiva. |
| **Tester de Datos, Integridad y Carga** | Álvaro Obregón | Verificación de integridad relacional MySQL, datos de prueba idempotentes, registro en bitácora (`Plan_Pruebas_Ejecucion_SGR.md`) y pruebas de estrés. |

**Entornos utilizados:** Entorno local aislado (`Python 3.14.4`, `Django 6.1.1`, `Selenium WebDriver`, ChromeDriver headless sobre servidor `wsgiref` en `127.0.0.1:8891`) y entorno de producción **AWS EC2** (`http://3.213.246.194/`, Ubuntu 26.04.1 LTS, Nginx puerto 80, MySQL 8.4.13).

## 3.2 Cronograma de Pruebas por Sprints (Guía 4)

| Sprint | Foco Principal de Testing | Evidencia / Entregable Generado | Estado |
| :--- | :--- | :--- | :---: |
| **Sprint 1** | Pruebas unitarias y de integración base (modelos ORM, migraciones, login y sesiones). | `manage.py check`, migraciones limpias y pruebas base de autenticación. | **Completado** |
| **Sprint 2** | Pruebas funcionales y de regresión de mantenedores CRUD, atenciones y Kanban. | `Plan_Pruebas_Manual_SGR.md` y 35 casos en `Plan_Pruebas_Ejecucion_SGR.md`. | **Completado** |
| **Sprint 3** | Pruebas de carga/rendimiento (`ab`), UAT y ampliación de suite idempotente. | Métricas ApacheBench (`E-01`..`E-03`) y `test_suite.py` ampliada (21 modelos). | **Completado** |
| **Sprint 4** | Pruebas de seguridad (ISO 27000 / RBAC / API JWT), compatibilidad y **Suite Selenium E2E**. | `test_api.py` (6/6), `test_selenium.py` (`SEL-01`..`SEL-06`), capturas reales y correcciones finales. | **Completado** |

## 3.3 Definición de Éxito (Criterios de Aceptación)

- **Cero defectos críticos o bloqueantes abiertos** al finalizar la ejecución de regresión y Selenium.
- **100% de funcionalidades críticas aprobadas:** autenticación, RBAC/permisos, creación de gestión + evidencia, sincronización 1-a-1 de 5 estados en Kanban, cálculo de metas (`<= 100%`) y API REST protegida.
- **Idempotencia garantizada:** las pruebas automatizadas (`test_suite.py` y `test_selenium.py`) restauran exactamente el conteo inicial de base de datos sin dejar datos basura.

[[PAGEBREAK]]

# 4. PLAN DE PRUEBAS EXISTENTE INTEGRADO

El equipo ya contaba con un plan formal de pruebas manuales, funcionales y de rendimiento almacenado en `plan_pruebas_existente/` (`Plan_Pruebas_Manual_SGR.md` y `Plan_Pruebas_Ejecucion_SGR.md`), el cual se mantiene y consolida junto con las suites Python automatizadas (`test_suite.py` y `test_api.py`):

| Bloque / Artefacto Previo | Casos | Alcance Cubierto | Resultado |
| :--- | :---: | :--- | :---: |
| **B4 — Acceso y Recuperación** | 6 | Login por rol, rechazo inválido, rutas protegidas, logout, PIN 6D y bloqueo de 3 intentos (`Plan_Pruebas_Ejecucion_SGR`). | **6/6 Aprobados** |
| **B5 — Organización y Perfiles** | 6 | Roles institucionales, grupos RBAC, dashboards por perfil, cambio de delegación y bloqueo (`Plan_Pruebas_Ejecucion_SGR`). | **6/6 Aprobados** |
| **B6 — Catálogos CRUD** | 6 | CRUDs Delegaciones, Ítems, Tipos, Subatenciones, Vecinos (Módulo 11) y exportación Excel (`.xlsx`). | **6/6 Aprobados** |
| **B8 — Gestiones Unificadas** | 6 | Registro unificado `GES/SOC`, búsqueda RUT AJAX, ficha social y derivación al Tubo (`Plan_Pruebas_Ejecucion_SGR`). | **6/6 Aprobados** |
| **B13 — Búsqueda, Exportación y UX** | 5 | Filtros, paginación, alertas SweetAlert2, exportación Excel y consistencia de tablas. | **5/5 Aprobados** |
| **B14 — Tubo de Trabajo Kanban** | 3 | Creación `TUB`, transición de estado y detección automática de atrasados. | **3/3 Aprobados** |
| **Estrés Histórico ApacheBench (`ab`)** | 3 | 500 peticiones (`c=20` / `c=50`) en `/login/`, `/` y `/mantenedores/delegaciones/` sobre AWS EC2 (`E-01`..`E-03`). | **3/3 Aprobados (0% error)** |
| **Suite Automatizada API (`test_api.py`)** | 6 | Emisión/refresco JWT, bloqueo `401`, CRUD Delegaciones `403`/`201`, serializadores diferenciados y Swagger UI. | **6/6 Aprobados (53.86s)** |
| **Suite Integral (`test_suite.py`)** | 17 bloques | Flujo end-to-end completo + regresión de 5 estados + restauración de 21 modelos (`OK - LIMPIO`). | **100% Aprobado** |

[[PAGEBREAK]]

# 5. NUEVO PLAN Y EJECUCIÓN DE PRUEBAS E2E CON SELENIUM WEBDRIVER

Para validar la experiencia real de usuario en navegador y certificar los cambios de la versión final, se implementó el script automatizado **`test_selenium.py`** dentro de `Informe final ing de software/`.

## 5.1 Matriz de Casos Diseñados y Ejecutados en Selenium

| ID | Caso de Prueba (Selenium E2E) | Tipo / Norma | Pasos Automatizados en DOM | Resultado Obtenido y Tiempo | Estado |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **`SEL-01`** | Autenticación UI: rechazo inválido y login Admin | Caja Negra / ISO 27001 A.9 | Abrir `/login/`, enviar usuario `admin` + clave errónea; verificar alerta y permanencia en `/login/`. Iniciar sesión Admin en `/` y verificar barra institucional. | Rechazo correcto; sesión Admin muestra `"Mantenedores CRUD"` (`21.71s`). | **Aprobado** |
| **`SEL-02`** | Protección de rutas sin sesión y bloqueo RBAC Operador | Seguridad / ISO 27001 A.9 | Sin cookie intentar acceso a mantenedor de usuarios -> redirect `/login/`. Con operador `mrojas` (`Matías Rojas`), intentar acceso restringido -> bloqueo; verificar `"Mis Metas"` en `/`. | Bloqueo efectivo en servidor y visibilidad de `"Mi Progreso en Metas"` (`4.09s`). | **Aprobado** |
| **`SEL-03`** | Creación UI de Gestión + Derivación a Tubo Kanban | Funcional / Integración BD | En formulario de nueva gestión, llenar RUT, solicitante `Vecino Selenium E2E`, estado `Ingresado`, activar `#toggleTubo`, ingresar fecha y enviar formulario. | Creados `GES-00465` y `TUB-00566` en estado `Ingresado`/`INGRESADO` (`8.11s`). | **Aprobado** |
| **`SEL-04`** | Tablero Kanban 5 columnas y sync bidireccional 1-a-1 | Funcional / Regresión | Abrir tablero Kanban, verificar 5 columnas (`1. Ingresados`..`5. Realizados`), ausencia de `"Vista Lista"`, transicionar tarjeta a `ATRASADO` y `REALIZADO`. | Sincronización exacta `ATRASADO <-> Atrasado` y `REALIZADO <-> Realizado` (`4.13s`). | **Aprobado** |
| **`SEL-05`** | Redirección `/agenda/` y filtro de derivadas al Tubo | Regresión / Usabilidad | Navegar a `/agenda/` verificando redirect al tablero resumen. Abrir filtro de derivadas al tubo verificando presencia de `GES-00465`. | Redirección `302 -> /agenda/resumen/` y filtro Tubo operativo (`2.08s`). | **Aprobado** |
| **`SEL-06`** | Compatibilidad responsiva y Swagger UI | Compatibilidad / API | Cambiar ventana a `390×844` en inicio, gestiones y tablero Kanban verificando ausencia de error 500; volver a `1440×900` y cargar `/api/docs/`. | Render responsivo correcto y Swagger UI operativo (`5.40s`). | **Aprobado** |

## 5.2 Evidencias Visuales Capturadas por Selenium WebDriver

![Figura 1: SEL-01 — Sesión autenticada Administrador verificada por Selenium en navegador real.](evidencias_selenium/SEL01_dashboard_admin.png)

![Figura 2: SEL-02 — Sesión Administrativo (`mrojas`) tras validar bloqueo RBAC y acceso a Mis Metas.](evidencias_selenium/SEL02_rbac_flash_metas.png)

![Figura 3: SEL-04 — Tablero Kanban de 5 columnas y confirmación SweetAlert2 tras sincronizar `TUB-00566` a `Realizado`.](evidencias_selenium/SEL04_kanban_5_columnas.png)

![Figura 4: SEL-05 — Libro General de Gestiones bajo filtro `/actividades/?filtro=tubo` mostrando `Vecino Selenium E2E` ya sincronizado en estado `REALIZADO`.](evidencias_selenium/SEL05_filtro_tubo_gestiones.png)

![Figura 5: SEL-06 — Prueba responsiva (`390×844 px`) del Tablero Kanban ejecutada por Selenium.](evidencias_selenium/SEL06_movil_responsivo.png)

![Figura 6: SEL-06 — Verificación automatizada de documentación OpenAPI / Swagger UI (`/api/docs/`).](evidencias_selenium/SEL06_swagger_ui.png)

**Verificación de Idempotencia tras `test_selenium.py`:**
- Tiempo total de ejecución: `48.83s` (`6/6` casos aprobados).
- Snapshot Inicial BD: `{'Vecino': 10, 'Actividad': 24, 'Evidencia': 24, 'Compromiso': 13, 'User': 11}`
- Snapshot Final BD: `{'Vecino': 10, 'Actividad': 24, 'Evidencia': 24, 'Compromiso': 13, 'User': 11}` -> `[OK - LIMPIO]`.

[[PAGEBREAK]]

# 6. CORRECCIONES DE CÓDIGO BASADAS EN TESTING E ISO/IEC 27000 (CRITERIO 3.1.5)

En estricto cumplimiento del **Criterio de Evaluación 3.1.5** (*"Genera corrección del código de desarrollo del prototipo, a partir de los resultados de las pruebas de testing y los estándares de seguridad ISO 27000"*), se documentan los defectos detectados durante las pruebas, los controles ISO/IEC 27001-27002 relacionados, la corrección implementada en código y el resultado de su repetición:

| Hallazgo | Problema Detectado en Testing | Estándar ISO 27000 / Seguridad Aplicado | Corrección Implementada en el Código | Repetición |
| :--- | :--- | :--- | :--- | :---: |
| **Hallazgo 1 (`SEL-03`)** | Al hacer clic en `#toggleTubo` (`y=960`) dentro de `1440×900`, Selenium lanzó excepción de intercepción al quedar fuera del área visible inicial. | Calidad UI / Automatización (usabilidad de formularios extensos). | Se incorporó desplazamiento centrado (`scrollIntoView`) antes de activar `#toggleTubo` y enviar `#formGestion` en `test_selenium.py`. | **Aprobado** (`SEL-03` ok en `8.11s`) |
| **Hallazgo 2 (`test_api.py`)** | Usuarios con mínimos privilegios podían ver campos sensibles (`rut`, `telefono`, `direccion`, `correo`) y faltaba validar BOLA/IDOR en endpoints CRUD. | **ISO/IEC 27001 A.9.4** (Control de acceso) y **A.18.1.4** (Privacidad / Ley 19.628). | Serializadores diferenciados (`Admin` vs `Operador`) en `api/serializers.py` (`620d3db`, `2c092e8`), ocultando PII y preservándola en `PUT/PATCH`. | **Aprobado** (`test_api.py` `6/6 OK`) |
| **Hallazgo 3 (`test_suite.py`)** | Creación simultánea de gestión + evidencia presentaba errores de flujo y el rechazo de evidencia mostraba alerta errónea de `"Error en Operación"`. | **ISO/IEC 27001 A.12.1 / A.14.2** (Integridad operacional y manejo seguro de errores). | Unificación transaccional de carga en `actividades/views.py` y cambio de `messages.error` a `messages.warning` en `detalle_evidencia` (`833273e`). | **Aprobado** (`test_suite.py` ok) |
| **Hallazgo 4 (`SEL-04`)** | Desfase de estados entre Gestiones (3) y Tubo Kanban (5) y existencia de vista lista redundante en `/agenda/`. | **ISO/IEC 27001 A.14.1** (Coherencia de integridad de datos transaccionales). | Migraciones `actividades.0011` y `agenda.0005` con 5 estados 1-a-1 (`Ingresado`..`Realizado`) y retiro de vista lista redirigiendo `/agenda/` a `/agenda/resumen/` (`f44901b`, `14efec4`). | **Aprobado** (`SEL-04`, `SEL-05` ok) |

[[PAGEBREAK]]

# 7. CONCLUSIONES Y BIBLIOGRAFÍA

## 7.1 Conclusiones
1. **Validación Integral en Navegador y Backend:** La combinación del plan de pruebas manuales/integración existente (`Plan_Pruebas_Ejecucion_SGR.md`, `test_suite.py`, `test_api.py`) con la nueva suite automatizada en navegador real **Selenium WebDriver** (`test_selenium.py`) certifica que el prototipo SGR cumple al 100% los flujos críticos, manteniendo total idempotencia en la base de datos (`0` residuos).
2. **Retroalimentación Directa al Código (Criterio 3.1.5):** Cada hallazgo obtenido en pruebas funcionales, API y seguridad impulsó mejoras concretas y verificables en código (protección de datos sensibles según ISO 27001 / Ley 19.628, unificación de 5 estados, corrección de mensajes de rechazo y evidencia simultánea).
3. **Preparación para Operación Municipal:** El despliegue en la instancia AWS EC2 (`http://3.213.246.194/`) con Nginx y MySQL 8.4.13 demostró disponibilidad estable y adaptación responsiva tanto en escritorio como en dispositivos móviles.

## 7.2 Bibliografía
- ISO/IEC (2022). *ISO/IEC 27000 & ISO/IEC 27001: Information security, cybersecurity and privacy protection*. International Organization for Standardization.
- Jones, C. (2011). *Estimación de costos y administración de proyectos de software*. México: McGraw Hill Interamericana.
- Pressman, R. (2010). *Ingeniería del software: Un enfoque práctico*. España: McGraw Hill Interamericana.
- Selenium Project (2025). *Selenium WebDriver Documentation*. Recuperado de https://www.selenium.dev/documentation/
- Sepúlveda, H. (2014). *Power Pitch Method: El arte de construir un Pitch para encantar a tus clientes y generar nuevos negocios*. [s. l.]: OMB.
- Sommerville, I. (2011). *Ingeniería de software*. México: Pearson Educación.
