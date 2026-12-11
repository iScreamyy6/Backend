# 1. PROPÓSITO Y ALCANCE DEL PLAN DE MANTENCIÓN

## 1.1 Objetivo Estratégico
Asegurar la **continuidad operacional, vigencia tecnológica, seguridad normativa y evolución controlada** del **Sistema de Gestión de Resultados (SGR)** de la Ilustre Municipalidad de La Serena una vez finalizada su etapa de entrega académica, garantizando que las cuatro delegaciones municipales (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro y Casco Histórico, `[D04]` Rural) operen sin interrupciones y el sistema escale de forma ordenada ante nuevas demandas municipales.

## 1.2 Marco de Referencia Utilizado
El plan adopta la taxonomía internacional **ISO/IEC 14764 (Software Maintenance)** combinada con controles operativos de **ISO/IEC 27001** y principios **ITIL** de gestión de incidentes:
- **Mantenimiento Preventivo:** actividades programadas para evitar fallos antes de que impacten a los usuarios (respaldos, monitoreo de recursos, parches del sistema operativo y validación de pruebas automatizadas).
- **Mantenimiento Correctivo:** diagnóstico y reparación acotada por Acuerdos de Nivel de Servicio (SLA) ante incidentes funcionales o de seguridad detectados en producción.
- **Mantenimiento Perfectivo / Evolutivo:** optimización de rendimiento de consultas, mejoras de experiencia de usuario y nuevas capacidades solicitadas por el municipio.
- **Mantenimiento Adaptativo:** actualización de componentes frente a cambios externos (versiones de Python/Django, motor MySQL, dominio municipal `.laserena.cl` o cambios normativos en protección de datos).

[[PAGEBREAK]]

# 2. GOBERNANZA, ROLES, RECURSOS Y HERRAMIENTAS

## 2.1 Roles y Responsabilidades de Mantención
Para garantizar trazabilidad y tiempos de respuesta definidos, la mantención se organiza en tres roles claramente delimitados:

| Rol Asignado | Responsable Propuesto | Funciones Principales en Mantención | Dedicación / Modalidad |
| :--- | :--- | :--- | :--- |
| **Administrador de Infraestructura, BD y Seguridad** | **Emanuel Román Serón** (o Contraparte TI Municipal) | Supervisión de AWS EC2, Nginx, servicio `sgr-django.service`, respaldos MySQL, renovación SSL/TLS, aplicación de parches de seguridad y control de accesos SSH/`.env`. | Guardia ante incidentes `P1`/`P2` + ventana mensual programada. |
| **Especialista Aplicativo y Soporte Funcional (Frontend / Django)** | **Benjamín Antipa** | Resolución de incidencias de interfaz web, ajustes en flujos de formularios, tablero Kanban, plantillas responsivas, reportes Excel y capacitación a nuevos funcionarios. | Atención `P2`/`P3` + mejoras trimestrales. |
| **Analista QA, Integridad de Datos y Regresión** | **Álvaro Obregón** | Ejecución periódica de `test_suite.py`, `test_api.py` y `test_selenium.py`, auditoría de integridad referencial en MySQL (`21` tablas), cierre de períodos de metas y certificación previa a cada pase a producción. | Certificación previa a despliegues + auditoría trimestral. |

## 2.2 Herramientas y Recursos Técnicos del Plan

| Ámbito | Herramienta / Recurso Utilizado | Uso Operativo Concreto en el SGR |
| :--- | :--- | :--- |
| **Control de Versiones y Despliegue** | **Git + GitHub (`iScreamyy6/Backend`)** | Ramas separadas para correcciones (`fix/*`) y mejoras (`feat/*`), prohibición de secretos vía `.gitignore` y trazabilidad de cambios antes de desplegar en producción. |
| **Control de Servicios y Web** | **`systemd` (`sgr-django.service`) + Nginx + `journalctl`** | Reinicio automático (`Restart=always`), proxy inverso en puerto `80`/`443` y revisión centralizada de trazas HTTP y errores WSGI. |
| **Respaldos y Motor de Datos** | **`mysqldump` + `cron` + MySQL `8.4.13`** | Exportación automática diaria comprimida del esquema `sgr_municipalidad`, respaldo semanal de carpeta `/media/evidencias/` y verificación de integridad `utf8mb4`. |
| **Certificación y Calidad** | **`test_suite.py`, `test_api.py`, `test_selenium.py`, `spectacular --validate`** | Validación automática integral sin dejar datos residuales antes de autorizar cualquier cambio en producción. |
| **Monitoreo y Salud** | **`curl` HTTP check + `free -m` / `df -h`** | Sonda programada de disponibilidad sobre `/login/` y `/api/schema/`, más alerta preventiva cuando RAM o disco superen el `80%` de uso. |

[[PAGEBREAK]]

# 3. CRONOGRAMA PROACTIVO DE MANTENIMIENTO POR FRECUENCIA

| Frecuencia | Tipo de Mantenimiento | Tareas Específicas a Ejecutar | Responsable | Verificación / Evidencia |
| :--- | :--- | :--- | :--- | :--- |
| **Diario (Automático `02:00 AM`)** | Preventivo | Respaldo incremental/completo de `sgr_municipalidad` vía `mysqldump` comprimido; sonda HTTP automática sobre `/login/` (`HTTP 200`). | Admin Infraestructura (`cron` + script backup) | Archivo `.sql.gz` fechado y log de código `200`. |
| **Semanal (Viernes `18:00`)** | Preventivo | Revisión de `journalctl -u sgr-django.service` y `error.log` de Nginx; control de uso de disco (`df -h`), RAM/SWAP (`free -m`) y sincronización externa de carpeta `/media/evidencias/`. | Admin Infraestructura + Soporte | Bitácora semanal sin alertas críticas de almacenamiento o HTTP `5xx`. |
| **Mensual (1er lunes)** | Preventivo / Adaptativo | Actualizaciones de seguridad Ubuntu (`unattended-upgrades`), revisión de paquetes críticos (`pip list --outdated`), auditoría de usuarios activos/inactivos por delegación y **prueba de restauración real de respaldo** en entorno local/staging. | Admin Infraestructura + Analista QA | Acta breve de restauración exitosa y nómina de cuentas depurada. |
| **Trimestral** (Inicio de período SGR) | Perfectivo / Preventivo | Apertura del nuevo trimestre en `resultados`, verificación de ponderaciones `<= 100%`, optimización de índices MySQL (`ANALYZE TABLE`), depuración de rechazos y ejecución de pruebas automatizadas. | Equipo Completo (3 roles) | Suites `test_suite`, `test_api` y Selenium al `100% OK`. |
| **Anual** | Adaptativo / Seguridad | Auditoría anual de cumplimiento **Ley N° 19.628** e **ISO/IEC 27001**, rotación planificada de `SECRET_KEY` y credenciales SMTP/BD, verificación/renovación de certificado SSL/TLS y evaluación de crecimiento de capacidad en nube. | Admin Infraestructura + Jefatura TI | Informe anual de auditoría y continuidad operativa. |

[[PAGEBREAK]]

# 4. GESTIÓN DE INCIDENTES Y ACUERDOS DE NIVEL DE SERVICIO (SLA)

Todo error reportado por las delegaciones municipales sigue un flujo estándar: **(1) Registro del ticket** con captura y rol afectado -> **(2) Reproducción controlada** en entorno local/staging -> **(3) Corrección y prueba automatizada de regresión** -> **(4) Despliegue controlado en AWS EC2** -> **(5) Cierre validado con el funcionario**.

| Prioridad | Criterio de Severidad (Ejemplo Real Municipal) | Tiempo Máximo de Respuesta | Tiempo Objetivo de Resolución | Protocolo Aplicado |
| :---: | :--- | :---: | :---: | :--- |
| **P1 — Crítica** | Caída total del portal (`502`/`500`), falla de acceso general al sistema, pérdida de conexión MySQL o incidente de seguridad/exposición de datos vecinales. | **15 minutos** | **<= 2 horas** | Atención inmediata, revisión en `journalctl` y Nginx, rollback al último commit estable o restauración desde respaldo diario. |
| **P2 — Alta** | Falla funcional en módulo medular sin caída global (ej.: error al derivar gestión al Tablero Kanban, fallo de validación en Bandeja de Evidencias o cálculo erróneo en Mis Metas). | **1 hora** | **<= 8 horas hábiles** | Corrección en rama `fix/*`, prueba de regresión en suite Python / Selenium y despliegue en ventana del mismo día. |
| **P3 — Media** | Inconveniente visual menor en pantalla móvil, error en un filtro secundario o exportación Excel con formato desajustado existiendo alternativa operativa. | **4 horas** | **<= 48 horas hábiles** | Corrección planificada en ciclo semanal sin interrumpir la jornada de atención al público. |
| **P4 — Baja / Evolutiva** | Mejora de usabilidad, ajuste de texto institucional, incorporación de nuevo catálogo o reporte adicional no bloqueante. | **1 día hábil** | **Próximo ciclo trimestral** | Evaluación de impacto con la contraparte municipal e inclusión en backlog del sprint perfecto/evolutivo. |

[[PAGEBREAK]]

# 5. PLAN DE ACTUALIZACIONES, OPTIMIZACIONES Y ESCALABILIDAD FUTURA

Para acompañar el crecimiento operativo de la Ilustre Municipalidad de La Serena sin reescribir la plataforma, se define una hoja de ruta técnica en **tres etapas evolutivas**:

## 5.1 Etapa 1 — Endurecimiento Inmediato de Producción (Corto Plazo: Mes 1)
1. **Archivo SWAP de `2 GB` en Ubuntu AWS EC2:** elimina el riesgo de saturación de memoria (`951 MiB` RAM actual) ante cargas simultáneas, importaciones Excel o tareas de mantenimiento.
2. **Dominio Municipal y Certificado HTTPS/TLS (`Let's Encrypt` + Certbot):** cifra el 100% del tráfico web y tokens JWT en tránsito, reemplazando el acceso actual por IP pública (`http://3.213.246.194/`).
3. **Automatización de Respaldos Fuera de la Instancia:** envío automático de copias `.sql.gz` hacia almacenamiento externo independiente del disco de la máquina virtual.

## 5.2 Etapa 2 — Optimización Funcional y Rendimiento (Mediano Plazo: Meses 2 a 4)
1. **Soporte PDF Multipágina en Ficha Social y Evidencias (`RF-06`):** ampliar el validador de adjuntos para permitir informes sociales y actas vecinales en PDF con límite de tamaño controlado (`<= 5 MB`) y visualización segura.
2. **Paginación Dinámica en Tablero Kanban:** implementar carga paginada o por trimestre cuando una delegación supere las `200` tarjetas históricas en estado `Realizado`, preservando tiempos de carga menores a `1 segundo`.
3. **Notificaciones Automáticas por Correo (`RF-10`):** envío de avisos programados mediante `cron` / tarea asíncrona ante compromisos próximos a vencer (`48 horas` antes) o evidencias devueltas para corrección.

## 5.3 Etapa 3 — Escalabilidad Institucional (Largo Plazo: Meses 5 a 12)
1. **Desacoplamiento de Base de Datos (Amazon RDS MySQL):** separar el motor de base de datos de la instancia de aplicación para permitir respaldos automáticos punto-en-el-tiempo y escalamiento vertical independiente.
2. **Almacenamiento Objeto para Evidencias (Amazon S3):** mover `/media/evidencias/` a almacenamiento S3 privado con URLs firmadas, evitando crecimiento ilimitado del disco local del servidor web.
3. **Expansión Multi-Dirección Municipal:** aprovechar el diseño modular (`organizacion`, `actividades`, `agenda`, `resultados`, `api`) y la API REST documentada (`/api/docs/`) para incorporar nuevas direcciones (DIDECO, SECPLAN, Inspección) o aplicaciones móviles de terreno sin alterar la base actual.
