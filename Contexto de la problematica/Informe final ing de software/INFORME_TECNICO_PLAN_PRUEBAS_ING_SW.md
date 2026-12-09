# 1. OBJETIVO Y ALCANCE DEL PLAN DE PRUEBAS

## 1.1 Objetivo del Plan de Pruebas
Definir la estrategia formal, recursos, cronograma, casos de prueba, criterios de aceptación y bitácora de resultados para validar integralmente el prototipo funcional **Sistema de Gestión de Resultados (SGR)** de la Ilustre Municipalidad de La Serena, asegurando el cumplimiento de los requerimientos funcionales (`RF-01`..`RF-10`), no funcionales (`RNF-01`..`RNF-05`), normas de calidad de software y controles de seguridad alineados con **ISO/IEC 27000** y **OWASP Top 10**, integrando tanto el plan de pruebas manual/integración existente del proyecto como la nueva batería automatizada End-to-End en navegador real mediante **Selenium WebDriver**.

## 1.2 Alcance del Plan de Pruebas

| Categoría | Elementos Incluidos / Excluidos |
| :--- | :--- |
| **Componentes a Probar (Dentro del Alcance)** | **1) Funcionalidades principales del sistema web:** autenticación dual, recuperación de contraseña (PIN 6D + token HMAC), 9 mantenedores CRUD + exportación Excel, atención ciudadana con cascada AJAX, ficha social, registro unificado con evidencia simultánea, tablero Kanban de 5 estados sincronizados 1-a-1, bandeja de evidencias, Semáforo y **Mis Metas**. **2) Integración con APIs y Bases de Datos:** endpoints REST v1 (`/api/v1/*`), JWT (`/api/token/`), OpenAPI 3 / Swagger UI (`/api/docs/`), serializadores diferenciados (Ley 19.628), integridad referencial en 21 tablas e idempotencia. **3) Interfaz de Usuario y Experiencia (UI/UX):** flujo real en navegador Chrome mediante **Selenium WebDriver**, alertas SweetAlert2, validaciones DOM y compatibilidad responsiva (`1440×900` escritorio y `390×844` móvil). |
| **Componentes No a Probar (Fuera del Alcance)** | **1)** Infraestructura física/virtual gestionada internamente por Amazon Web Services. **2)** Servicios externos de terceros no controlados por el equipo (disponibilidad interna de servidores SMTP de Google o navegadores obsoletos fuera de Chrome/Edge actuales). **3)** Módulos externos futuros no contemplados en esta entrega (firma electrónica avanzada o pasarela de pagos). |

[[PAGEBREAK]]

# 2. ESTRATEGIA DE PRUEBAS Y JUSTIFICACIÓN TÉCNICA

Con base en la arquitectura **Django 6.1.1 (MVT) + DRF/SimpleJWT + MySQL 8.4.13** y las instrucciones de la asignatura, se seleccionaron seis tipos de prueba complementarios. A continuación se fundamenta técnicamente la elección de cada uno:

| Tipo de Prueba | Enfoque | Herramienta Aplicada | Justificación Técnica de la Selección |
| :--- | :--- | :--- | :--- |
| **1. Pruebas Funcionales E2E en Navegador** | Caja Negra | **Selenium WebDriver (`test_selenium.py`) + Chrome** | Valida la aplicación tal como la opera un funcionario municipal real: ejecución de JavaScript, visibilidad condicional de campos (`#toggleTubo`), llenado de selects DOM, redirecciones HTTP, modales SweetAlert2 y persistencia final en BD. |
| **2. Pruebas de Integración y Reglas de Negocio** | Caja Blanca / Gris | **Django Test Client (`test_suite.py`)** | Permite inspeccionar directamente los modelos ORM (`Actividad`, `Compromiso`, `MetaFuncionario`, `Evidencia`), comprobar cálculos exactos (tope `<= 100%`, sincronización 1-a-1 de 5 estados) y verificar `BASELINE == FINAL` en los 21 modelos. |
| **3. Pruebas de API REST y Contrato OpenAPI** | Caja Negra / Contrato | **`test_api.py` (`APITestCase`) + `spectacular --validate`** | El SGR expone servicios REST con autenticación stateless JWT. Estas pruebas certifican códigos HTTP (`200`, `201`, `401`, `403`), rotación de tokens, prevención de BOLA/IDOR, throttling y validez del esquema OpenAPI 3. |
| **4. Pruebas de Regresión Automatizadas** | Caja Negra + Blanca | **`test_suite.py` + `test_selenium.py`** | Tras corregir defectos reportados en entregas previas (carga simultánea de evidencia, alerta en rechazo, Kanban de 5 estados, eliminación de lista duplicada), la suite de regresión asegura que las correcciones no rompan flujos existentes. |
| **5. Pruebas de Seguridad (ISO/IEC 27000 y OWASP)** | Caja Gris | **`test_suite.py`, `test_api.py`, `test_selenium.py`** | El sistema almacena datos personales sensibles (RUT, domicilio, fichas sociales FIBE). Verificar control de acceso RBAC (ISO 27001 A.9), protección de rutas sin sesión, ocultamiento de datos sensibles (Ley 19.628) y tokens HMAC valida el cumplimiento normativo. |
| **6. Pruebas de Compatibilidad y Rendimiento** | Caja Negra | **Selenium (viewports) + ApacheBench (`ab`) histórico + `curl` EC2** | Garantiza operación correcta en escritorio (`1440×900`) y móvil (`390×844`) en navegador real, complementado con mediciones de latencia de la instancia cloud AWS EC2 (`3.213.246.194`). |

[[PAGEBREAK]]

# 3. RECURSOS, CRONOGRAMA POR SPRINTS Y DEFINICIÓN DE ÉXITO

## 3.1 Equipo y Recursos de Prueba

| Rol en Pruebas | Integrante Responsable | Responsabilidades Asignadas |
| :--- | :--- | :--- |
| **Representante / Lead QA & Seguridad** | Emanuel Román Serón | Diseño de arquitectura de pruebas, seguridad RBAC/ISO 27000, API (`test_api.py`), automatización Selenium y corrección en backend. |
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

| Bloque / Artefacto Previo | Casos | Alcance Cubierto | Resultado Consolidado |
| :--- | :---: | :--- | :---: |
| **B4 — Acceso y Recuperación** (`Plan_Pruebas_Ejecucion_SGR`) | 6 | Login por rol, rechazo inválido, rutas protegidas, logout, código 6D, bloqueo 3 intentos. | **6/6 Aprobados** |
| **B5 — Organización y Perfiles** (`Plan_Pruebas_Ejecucion_SGR`) | 6 | Roles institucionales, grupos RBAC, dashboards por perfil, cambio de delegación, bloqueo administrativo. | **6/6 Aprobados** |
| **B6 — Catálogos CRUD** (`Plan_Pruebas_Ejecucion_SGR`) | 6 | CRUDs Delegaciones, Ítems, Tipos, Subatenciones, Vecinos (Módulo 11) y exportación `.xlsx`. | **6/6 Aprobados** |
| **B8 — Gestiones Unificadas** (`Plan_Pruebas_Ejecucion_SGR`) | 6 | Registro unificado `GES/SOC`, búsqueda RUT AJAX, ficha social y derivación al Tubo. | **6/6 Aprobados** |
| **B13 — Búsqueda, Exportación y UX** (`Plan_Pruebas_Ejecucion_SGR`) | 5 | Filtros, paginación, alertas SweetAlert2, exportación Excel y consistencia de tablas. | **5/5 Aprobados** |
| **B14 — Tubo de Trabajo Kanban** (`Plan_Pruebas_Ejecucion_SGR`) | 3 | Creación `TUB`, transición de estado, detección automática de atrasados. | **3/3 Aprobados** |
| **Estrés Histórico ApacheBench** (`E-01`..`E-03` sobre AWS) | 3 | 500 peticiones (`c=20` / `c=50`) en `/login/`, `/` y `/mantenedores/delegaciones/`. | **3/3 Aprobados (0% error)** |
| **Suite Automatizada API (`test_api.py`)** | 6 | Emisión/refresco JWT, bloqueo `401`, CRUD Delegaciones `403/201`, serializadores diferenciados, Swagger UI. | **6/6 Aprobados (53.86s)** |
| **Suite Integral (`test_suite.py`)** | 17 bloques | Flujo end-to-end completo + regresión de 5 estados + restauración de 21 modelos (`OK - LIMPIO`). | **100% Aprobado** |

[[PAGEBREAK]]

# 5. NUEVO PLAN Y EJECUCIÓN DE PRUEBAS E2E CON SELENIUM WEBDRIVER

Para validar la experiencia real de usuario en navegador y certificar los cambios de la versión final, se implementó el script automatizado **`test_selenium.py`** dentro de `Informe final ing de software/`.

## 5.1 Matriz de Casos Diseñados y Ejecutados en Selenium

| ID | Caso de Prueba (Selenium E2E) | Tipo / Norma | Pasos Automatizados en DOM | Resultado Obtenido y Tiempo | Estado |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **`SEL-01`** | Autenticación UI: rechazo inválido y login Admin | Caja Negra / ISO 27001 A.9 | Abrir `/login/`, enviar usuario `admin` + clave errónea; verificar alerta y permanencia en `/login/`. Iniciar sesión Admin en `/` y verificar barra institucional. | Rechazo correcto; sesión Admin muestra `"Mantenedores CRUD"` (`21.71s`). | **Aprobado** |
| **`SEL-02`** | Protección de rutas sin sesión y bloqueo RBAC Operador | Seguridad / ISO 27001 A.9 | Sin cookie intentar `/mantenedores/usuarios/` -> redirect `/login/`. Con operador `flash`, intentar `/mantenedores/usuarios/` -> bloqueo; verificar `"Mis Metas"` en `/`. | Bloqueo efectivo en servidor y visibilidad de `"Mi Progreso en Metas"` (`4.09s`). | **Aprobado** |
| **`SEL-03`** | Creación UI de Gestión + Derivación a Tubo Kanban | Funcional / Integración BD | En `/actividades/nueva/`, llenar RUT, solicitante `Vecino Selenium E2E`, estado `Ingresado`, activar `#toggleTubo`, ingresar fecha y enviar formulario. | Creados `GES-00465` y `TUB-00566` en estado `Ingresado`/`INGRESADO` (`8.11s`). | **Aprobado** |
| **`SEL-04`** | Tablero Kanban 5 columnas y sync bidireccional 1-a-1 | Funcional / Regresión | Abrir `/agenda/resumen/`, verificar 5 columnas (`1. Ingresados`..`5. Realizados`), ausencia de `"Vista Lista"`, transicionar tarjeta a `ATRASADO` y `REALIZADO`. | Sincronización exacta `ATRASADO <-> Atrasado` y `REALIZADO <-> Realizado` (`4.13s`). | **Aprobado** |
| **`SEL-05`** | Redirección `/agenda/` y filtro `/actividades/?filtro=tubo` | Regresión / Usabilidad | Navegar a `/agenda/` verificando redirect a `/agenda/resumen/`. Abrir `/actividades/?filtro=tubo` verificando presencia de `GES-00465`. | Redirección `302 -> /agenda/resumen/` y filtro Tubo operativo (`2.08s`). | **Aprobado** |
| **`SEL-06`** | Compatibilidad responsiva y Swagger UI | Compatibilidad / API | Cambiar ventana a `390×844` en `/`, `/actividades/` y `/agenda/resumen/` verificando ausencia de error 500; volver a `1440×900` y cargar `/api/docs/`. | Render responsivo correcto y Swagger UI operativo (`5.40s`). | **Aprobado** |

## 5.2 Evidencias Visuales Capturadas por Selenium WebDriver

![Figura 1: SEL-01 — Sesión autenticada Administrador verificada por Selenium en navegador real.](evidencias_selenium/SEL01_dashboard_admin.png)

![Figura 2: SEL-02 — Sesión Administrativo (`flash`) tras validar bloqueo RBAC y acceso a Mis Metas.](evidencias_selenium/SEL02_rbac_flash_metas.png)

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

| Hallazgo / Prueba | Problema Detectado en Testing | Estándar ISO 27000 / Seguridad Aplicado | Corrección Implementada en el Código | Repetición |
| :--- | :--- | :--- | :--- | :---: |
| **Hallazgo 1 (`test_selenium.py` `SEL-03`)** | Al intentar hacer clic en el checkbox `#toggleTubo` (`y=960`) dentro de un viewport `1440×900`, Selenium lanzó `ElementClickInterceptedException` al encontrarse fuera del área visible inicial. | Calidad UI/Automatización (usabilidad de formularios largos). | Se agregó desplazamiento automático centrado (`scrollIntoView({block: 'center'})`) antes de activar `#toggleTubo` y enviar `#formGestion` en `test_selenium.py`. | **Aprobado** (`SEL-03` ok en `8.11s`) |
| **Hallazgo 2 (`test_api.py` + Auditoría Privacidad)** | Usuarios con mínimos privilegios podían ver campos sensibles (`rut`, `telefono`, `direccion`, `correo`) y faltaba validar BOLA/IDOR en endpoints CRUD. | **ISO/IEC 27001 A.9.4** (Control de acceso a información) e **A.18.1.4** (Privacidad y protección de PII / Ley 19.628). | Implementación de serializadores diferenciados (`*AdminSerializer` vs `*OperadorSerializer`) en `api/serializers.py` (`620d3db`, `2c092e8`), ocultando campos sensibles y preservándolos en `PUT/PATCH`. | **Aprobado** (`test_api.py` `6/6 OK`) |
| **Hallazgo 3 (`test_suite.py` Regresión)** | Creación simultánea de gestión + evidencia presentaba errores de flujo y el rechazo de evidencia mostraba un modal erróneo de `"Error en Operación"`. | **ISO/IEC 27001 A.12.1 / A.14.2** (Integridad operacional y manejo seguro de errores). | Unificación transaccional de carga de evidencia en `actividades/views.py` y reemplazo de `messages.error` por `messages.warning` en `detalle_evidencia` (`833273e`). | **Aprobado** (`test_suite.py` ok) |
| **Hallazgo 4 (`test_suite.py` + `SEL-04`)** | Desfase de estados entre Gestiones (3) y Tubo Kanban (5) y existencia de lista redundante en `/agenda/`. | **ISO/IEC 27001 A.14.1** (Coherencia de integridad de datos transaccionales). | Migraciones `actividades.0011` y `agenda.0005` con 5 estados exactos 1-a-1 (`Ingresado`..`Realizado`) y retiro de `lista_compromisos` redirigiendo `/agenda/` a `/agenda/resumen/` (`f44901b`, `14efec4`). | **Aprobado** (`SEL-04`, `SEL-05` ok) |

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
