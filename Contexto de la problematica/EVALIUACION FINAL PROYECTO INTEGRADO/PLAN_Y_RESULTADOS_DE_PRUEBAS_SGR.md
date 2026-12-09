# 1. PLAN Y PROTOCOLO DE PRUEBAS

El protocolo de verificación del **Sistema de Gestión de Resultados (SGR)** abarca siete categorías de prueba diseñadas para certificar la integridad funcional, seguridad, base de datos, manejo de errores, casos de borde y disponibilidad en AWS EC2.

## 1.1 Categorías y Cobertura del Plan

| Categoría | Alcance Evaluado | Mecanismo / Herramienta |
| :--- | :--- | :--- |
| **Funcionales (E2E)** | Login/Logout, 9 Mantenedores CRUD + `.xlsx`, Atenciones, Ficha Social, Gestiones unificadas, Evidencia simultánea, Kanban 5 estados sincronizados 1-a-1, Semáforo y Mis Metas. | `test_suite.py` (ejecución sobre entorno aislado) |
| **Seguridad y Permisos (RBAC)** | Bloqueo a usuarios no autenticados (`302`/`401`), bloqueo a `Administrativo` en mantenedores/dictámenes (`403`/`302`), restricción de tarjeta ajena en Kanban, aislamiento por delegación, ocultamiento de datos sensibles (CRUD y API). | `test_suite.py`, `test_api.py` |
| **Recuperación de Contraseña** | Generación de PIN 6D, rechazo de código erróneo, aprobación de código válido, generación de token HMAC-SHA256 e invalidación tras un uso. | `test_suite.py` |
| **Base de Datos e Idempotencia** | Snapshot inicial vs final idéntico de los **21 modelos** ORM tras crear, editar y eliminar registros; integridad referencial y códigos correlativos únicos. | `test_suite.py` |
| **Casos de Borde y Reglas de Negocio** | Bloqueo al asignar sumatoria de ponderaciones > 100%, exigencia de meta > 0, período vigente obligatorio, evidencia cualitativa con avance 0, requerir info sin observación rechazado, envío de RUT enmascarado en API rechazado. | `test_suite.py`, `test_api.py` |
| **API REST y Esquema OpenAPI** | Emisión/refresco JWT, `IsAdminOrReadOnly`, serializadores diferenciados, manejo JSON de excepciones, throttling (`60/min` anon, `300/min` user) y validación OpenAPI 3. | `test_api.py`, `manage.py spectacular --validate` |
| **Despliegue y Disponibilidad AWS** | Respuesta HTTP `200` en `/login/`, `/wireframes/` y redirección `302` `/agenda/` -> `/agenda/resumen/` vía Nginx en `3.213.246.194`. | `curl` + verificación `systemctl status` |

---

# 2. RESULTADOS DE EJECUCIÓN Y COMPARACIÓN NUMÉRICA

## 2.1 Resumen de Ejecución de Suites Automatizadas (Versión Final)

| Suite / Verificación | Casos / Secciones | Resultado Esperado | Resultado Obtenido | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **`manage.py check`** | Verificación estructural Django | 0 errores / 0 advertencias | `System check identified no issues (0 silenced)` | **Aprobado** |
| **`spectacular --validate`** | Validación OpenAPI 3 / Swagger | Código de salida 0 sin errores de esquema | Exit code `0` sin warnings | **Aprobado** |
| **`test_api.py`** | 6 casos REST + JWT + Ley 19.628 | `Ran 6 tests — OK` | `Ran 6 tests in 53.859s — OK` | **Aprobado** |
| **`test_suite.py`** | Cobertura integral E2E + 21 modelos | 100% aserciones ok; `BASELINE == FINAL` | 100% ok; `21/21` modelos en `OK - LIMPIO` | **Aprobado** |
| **Verificación HTTP AWS EC2** | `/login/`, `/agenda/` en `3.213.246.194` | HTTP `200` en login; `302` Kanban en `/agenda/` | `200` en `/login/`, `302 -> /agenda/resumen/` | **Aprobado** |

## 2.2 Comparación Numérica Esperada vs Obtenida en Reglas Críticas

| Caso de Cálculo / Borde | Entrada de Prueba | Resultado Esperado | Resultado Obtenido | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **Ponderación Meta Cuantitativa** | 1 gestión aprobada + impacto `Cuantitativa` | `avance_actual`: `0 -> 1` | `0 -> 1` verificado en BD | **Aprobado** |
| **Gestión Cualitativa Aprobada** | 1 gestión aprobada + impacto `Cualitativa` | No pondera porcentaje (`avance = 0`) | `avance = 0` verificado | **Aprobado** |
| **Suma de Ponderaciones > 100%** | Asignar meta superando suma `100%` en trimestre | Validación rechaza registro (`HTTP 400 / Error`) | Bloqueo confirmado sin guardar | **Aprobado** |
| **Sincronización 5 Estados (1-a-1)** | Transicionar `Ingresado`, `Pendiente`, `En Proceso`, `Atrasado`, `Realizado` | `Actividad.estado` coincide 1-a-1 con `Compromiso.estado` | 5/5 pares verificados en ambos sentidos | **Aprobado** |
| **Idempotencia Base de Datos** | Creación y limpieza de todos los registros de suite | `BASELINE_SNAPSHOT == FINAL_SNAPSHOT` (21 modelos) | Exactamente igual (24 `Actividad`, 13 `Compromiso`, 10 `Vecino`, etc.) | **Aprobado** |

[[PAGEBREAK]]

# 3. REGISTRO DE DISCREPANCIAS, CORRECCIONES Y REPETICIÓN DE PRUEBAS

Durante las rondas de validación real sobre el sistema se detectaron discrepancias concretas que fueron documentadas, analizadas en código, corregidas y re-evaluadas con éxito:

| ID | Defecto / Discrepancia Detectada | Análisis de Causa Raíz | Corrección Implementada (Commit) | Resultado de Repetición |
| :--- | :--- | :--- | :--- | :--- |
| **DEF-01** | Al crear gestión con evidencia simultánea aparecía mensaje de error o riesgo de duplicidad. | Procesamiento desacoplado de carga de imagen respecto de la transacción de `Actividad`. | Integración atómica de carga en `formulario_actividad` y prueba regresiva en `test_suite.py` (`833273e`). | **Aprobado** (crea 1 `Actividad` + 1 `Evidencia` sin errores) |
| **DEF-02** | Al rechazar una evidencia, el sistema disparaba el modal rojo "Error en Operación". | La vista emitía `messages.error(...)` al dictaminar `Rechazada`, activando el modal genérico de error en `base.html`. | Cambio a `messages.warning(...)` para dictámenes de rechazo/observación (`833273e`). | **Aprobado** (alerta informativa correcta, estado `Rechazada` guardado) |
| **DEF-03** | Gestiones derivadas al editar no aparecían en el Kanban del funcionario y sus estados no coincidían 1-a-1 (`3` vs `5` estados). | `Actividad.estado` solo tenía 3 opciones y `editar_actividad` no propagaba ni vinculaba consistentemente al Kanban. | Migraciones `0011` y `0005` con 5 estados exactos 1-a-1 (`Ingresado`..`Realizado`) y sincronización bidireccional (`833273e`, `f44901b`). | **Aprobado** (verificado en las 5 transiciones ida y vuelta) |
| **DEF-04** | Lista duplicada en `/agenda/` duplicaba la función del filtro `/actividades/?filtro=tubo`. | Existía `lista_compromisos` en paralelo al libro filtrado de Gestiones. | Eliminación de `lista_compromisos`, limpieza de enlaces y redirección de `/agenda/` hacia `/agenda/resumen/` (`14efec4`). | **Aprobado** (`/agenda/` -> `302 /agenda/resumen/`, filtro `/actividades/?filtro=tubo` -> `200`) |
| **DEF-05** | Usuarios con mínimos privilegios visualizaban datos sensibles o podían alterar registros vía API. | Serializadores sin diferenciación total ni protección ante `PUT`/`PATCH` parciales y BOLA. | Serializadores `*Admin` vs `*Operador` con ocultamiento de campos sensibles y validación BOLA (`620d3db`, `2c092e8`). | **Aprobado** (`test_04` y `test_05` en `test_api.py` -> OK) |
| **DEF-06** | Ejecución remota simultánea de `test_suite.py` junto con `sgr-django` saturó la memoria de la instancia EC2 (`951 MiB`, `0 B` swap). | Concurrencia de servidor Django activo + suite completa en micro-instancia sin archivo swap. | Reinicio controlado de EC2, validación de migraciones y `systemctl active`; pruebas pesadas certificadas en local sobre el mismo commit y verificación HTTP en vivo en EC2. | **Aprobado** (servicio `active` y HTTP `200` restaurados) |

---

# 4. DISTINCIÓN DE PRUEBAS: APROBADAS, FALLIDAS Y NO EJECUTADAS

En cumplimiento estricto de trazabilidad de calidad, se distingue entre pruebas aprobadas, fallos históricos corregidos y pruebas **no ejecutadas** en el ciclo final:

| Estado Final | Casos Incluidos | Detalle y Justificación Técnica |
| :--- | :--- | :--- |
| **Aprobado (Ejecutadas en Versión Final)** | `test_suite.py` completo, `test_api.py` (6/6), `manage.py check`, `spectacular --validate`, verificación HTTP `200`/`302` en AWS EC2 (`3.213.246.194`) y capturas responsivas `1440×900` / `390×844`. | Ejecutadas posteriormente al último cambio funcional (`14efec4`), sin fallos pendientes y con `21/21` modelos limpios. |
| **Fallido (Histórico — Corregido y Re-aprobado)** | `DEF-01` a `DEF-06` detallados en la Sección 3. | Todas las fallas detectadas en ciclos previos fueron corregidas en código y re-validadas con éxito antes del cierre. **Actualmente existen 0 fallos abiertos.** |
| **No Ejecutado (Con Justificación)** | 1) Prueba de estrés ApacheBench (`ab`) concurrente sobre la nueva instancia `3.213.246.194`.<br/>2) Ejecución directa de `test_suite.py` dentro del servidor productivo AWS EC2.<br/>3) Envío interactivo real a casilla SMTP externa en entorno sin credenciales SMTP en `.env` local. | 1-2) Omitidas deliberadamente en la micro-instancia (`951 MiB` RAM, `0 B` swap) tras observar `DEF-06`, para no comprometer la disponibilidad operativa antes de la defensa.<br/>3) En entorno local sin credenciales SMTP configuradas se valida vía `console.EmailBackend` y flujo completo de PIN/token HMAC. |
