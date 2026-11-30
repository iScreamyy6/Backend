# PRESENTACIÓN OFICIAL DE PROYECTO INTEGRADO (DIAPOSITIVAS)
## SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — ILUSTRE MUNICIPALIDAD DE LA SERENA
### EVALUACIÓN 3 UNIDAD 3 — DEFENSA DE 15 MINUTOS (FORMATO HORIZONTAL CON PANTALLAZOS REALES)

---

## DIAPOSITIVA 1 | PORTADA INSTITUCIONAL
**Categoría:** Identificación y Proyecto | **Tiempo:** 00:00 - 01:00

```
+---------------------------------------------------------------------------------------------------------+
| UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA                                                |
| ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES | INGENIERÍA EN INFORMÁTICA                        |
+---------------------------------------------------------------------------------------------------------+
|                                                                                                         |
|       SISTEMA DE GESTIÓN DE RESULTADOS (SGR)                                                            |
|       Plataforma de Trazabilidad Territorial y Cumplimiento de Metas Institucionales                    |
|       Ilustre Municipalidad de La Serena                                                                |
|                                                                                                         |
|  Evaluación: Evaluación 3 Unidad 3 — Proyecto Integrado                                                  |
|  Docente Evaluadora: Mariavictoria Freites Ayala                                                        |
|  Integrantes del Equipo:                                                                                |
|    • Emanuel Román Serón   — Scrum Master / Backend & Cloud Architecture                                |
|    • Benjamín Antipa       — Development Team / Frontend & UX Logic                                     |
|    • Álvaro Obregón        — Development Team / Data, Quality & Security                                |
|                                                                                                         |
|  Entorno Productivo AWS: http://3.213.246.194:8000/                                                      |
|  Repositorio Oficial:    https://github.com/iScreamyy6/Backend                                          |
|  Fecha de Defensa:       30 de noviembre de 2026                                                        |
+---------------------------------------------------------------------------------------------------------+
```

---

## DIAPOSITIVA 2 | PROBLEMÁTICA TERRITORIAL Y DESAFÍO MUNICIPAL
**Categoría:** Diagnóstico del Negocio | **Tiempo:** 01:00 - 02:00 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Dispersión Geográfica de La Serena:**
  - Más de 250.000 habitantes distribuidos en un territorio comunal heterogéneo atendido por 6 delegaciones (La Antena, Las Compañías, Centro Histórico, La Pampa, Avenida del Mar y Rural Cordillera).
- **El Diagnóstico Crítico (Estado Anterior):**
  - **Aislamiento Operativo:** Delegaciones operando como islas desconectadas sin visibilidad centralizada.
  - **Vulnerabilidad de Datos:** Registro en cuadernos y planillas Excel locales, expuestos a pérdida y fallos de privacidad (Ley N° 19.628).
  - **Pérdida de Compromisos:** Demandas vecinales en terreno sin seguimiento ni responsables técnicos.
  - **Metas Opacas:** Imposibilidad de medir el avance real de las metas institucionales (PMG) con evidencias.
- **Objetivo Estratégico:** Centralizar la gestión municipal en una plataforma web y móvil empresarial construida sobre Django y MySQL, desplegada en producción en AWS.

**Pantallazo Real Incorporado:** `01_login.png` (Acceso seguro institucional que reemplaza la dispersión).

---

## DIAPOSITIVA 3 | ARQUITECTURA DE LA SOLUCIÓN Y DASHBOARD COMUNAL
**Categoría:** Solución Integral y Visión Ejecutiva | **Tiempo:** 02:00 - 03:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Centralización de la Gestión Municipal:**
  - El SGR articula en un solo entorno productivo la atención presencial de vecinos, las inspecciones territoriales y la rendición de cuentas institucional.
- **Componentes Visibles en Pantalla (Dashboard Real):**
  - **Selector de Delegación Activa:** Conmutador en cabecera que permite al supervisor alternar entre su delegación local o la **Vista Consolidada Comunal (Todas)**.
  - **Métricas Clave en Tiempo Real:** Volumen de atenciones por sector, índice de cumplimiento porcentual y compromisos activos en terreno.
  - **Menú Lateral Jerarquizado:** Acceso restringido por rol a Mantenedores, Atenciones, Tubo de Trabajo, Metas y Evidencias.
- **Ergonomía:** Paleta institucional municipal (`#1E3A8A`) y cumplimiento estricto de accesibilidad WCAG 2.1 AA.

**Pantallazo Real Incorporado:** `02_dashboard_comunal.png` (Panel principal con métricas ejecutivas y selector de delegación).

---

## DIAPOSITIVA 4 | MANTENEDORES MAESTROS Y ESTRUCTURA TERRITORIAL
**Categoría:** Administración y Modelamiento Territorial | **Tiempo:** 03:00 - 04:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Estructuración Geográfica y Administrativa:**
  - **Delegaciones Municipales:** Registro de sedes comunales con código, nombre y comuna.
  - **Territorios y Sectores:** Subdivisión barrial vinculada a cada delegación mediante relaciones en cascada.
  - **Juntas de Vecinos:** Padrón de organizaciones comunitarias con registro de directivas y vigencia jurídica.
  - **Roles y Usuarios:** Perfiles diferenciados según atribuciones legales (Administrador, Supervisor, Funcionario).
- **Integridad Referencial Garantizada:**
  - Claves foráneas protegidas con `on_delete=models.PROTECT`: ningún territorio o delegación puede eliminarse si tiene atenciones o compromisos vinculados.
  - **Exportación a Excel:** Reportería tabular instantánea para auditorías.

**Pantallazo Real Incorporado:** `11_mantenedor_delegaciones.png` (Mantenedor territorial de delegaciones y sectores).

---

## DIAPOSITIVA 5 | PADRÓN VECINAL Y VALIDACIÓN DE RUT (MÓDULO 11)
**Categoría:** Identificación Ciudadana y Validaciones | **Tiempo:** 04:00 - 05:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Padrón de Vecinos Normalizado:**
  - Base de datos ciudadana unificada con restricción de unicidad estricta en el RUT (`unique=True`).
  - Indexación con `db_index=True` para búsquedas instantáneas en ventanilla.
- **Validación Algorítmica Dual (Módulo 11):**
  - **En Cliente:** Validación inmediata en JavaScript con formateo automático de puntos y guion.
  - **En Servidor:** Método `clean_rut()` en formularios Django que recalcula el dígito verificador:
    ```python
    suma = sum(int(d)*m for d,m in zip(reversed(cuerpo), [2,3,4,5,6,7]*3))
    esperado = 11 - (suma % 11)
    dv_calc = 'K' if esperado==10 else '0' if esperado==11 else str(esperado)
    if dv != dv_calc: raise ValidationError('RUT Inválido')
    ```

**Pantallazo Real Incorporado:** `12_mantenedor_vecinos.png` (Padrón de vecinos con RUT, contacto y Junta de Vecinos).

---

## DIAPOSITIVA 6 | VENTANILLA ÚNICA DE ATENCIONES CIUDADANAS (FOLIOS ATC)
**Categoría:** Operación en Ventanilla y Captura Ágil | **Tiempo:** 05:00 - 06:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Atención Eficiente en Menos de 90 Segundos:**
  - Búsqueda predictiva del vecino por RUT; si no existe, modal de registro rápido en la misma pantalla.
- **Selectores en Cascada Asíncrona (AJAX):**
  - Al seleccionar el *Tipo de Atención* (Social, Aseo y Ornato, Seguridad), se dispara una llamada `fetch` a `/api/subatenciones/` que repuebla dinámicamente el selector de subatenciones sin recargar la página.
- **Emisión de Folio Institucional:**
  - Generación automática de código unívoco `ATC-XXXXX` para comprobante vecinal.
  - Derivación inmediata hacia cuadrillas de terreno o ficha de ayuda social.

**Pantallazo Real Incorporado:** `04_atencion_crear.png` (Formulario de nueva atención ciudadana con campos dinámicos).

---

## DIAPOSITIVA 7 | BANDEJA CENTRALIZADA DE ATENCIONES Y SEGUIMIENTO
**Categoría:** Trazabilidad y Monitoreo de Demandas | **Tiempo:** 06:00 - 07:00 | **Expositor:** Benjamín Antipa / Álvaro Obregón

### Contenido de la Diapositiva:
- **Registro Histórico y Auditoría Vecinal:**
  - Bandeja unificada con el histórico completo de atenciones realizadas en la comuna.
  - Búsqueda por folio, RUT de vecino, fecha y delegación ejecutante.
- **Segmentación Operativa por Estado:**
  - Badges con código semántico de colores: *Ingresada*, *Derivada a Terreno*, *Finalizada*.
  - **Exportación a Planilla Excel:** Permite a los directores descargar la nómina de atenciones por rango de fechas para rendiciones al Concejo Municipal.
- **Aislamiento Territorial:** El funcionario operativo solo visualiza las atenciones correspondientes a su delegación activa.

**Pantallazo Real Incorporado:** `03_atenciones_lista.png` (Listado y filtros de atenciones ciudadanas con exportación).

---

## DIAPOSITIVA 8 | TUBO DE TRABAJO: AGENDA DE COMPROMISOS EN TERRENO
**Categoría:** Despliegue Operativo y Trabajo en Terreno | **Tiempo:** 07:00 - 08:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Gestión de Compromisos Territoriales:**
  - Canaliza los compromisos adquiridos en asambleas comunitarias, operativos de aseo y reparaciones de infraestructura barrial.
  - Cada tarea cuenta con código unívoco `TUB-XXXXX`, técnico responsable asignado, sector vecinal y fecha límite de cumplimiento.
- **Detección Automática de Atrasos:**
  - Regla automática del sistema: si `fecha_compromiso < hoy and estado != 'REALIZADO'`, el sistema marca el compromiso con badge *Atrasado* en rojo.
  - Permite a los supervisores reasignar cuadrillas antes de incumplir los plazos municipales.

**Pantallazo Real Incorporado:** `05_tubo_trabajo.png` (Agenda de compromisos y tareas territoriales).

---

## DIAPOSITIVA 9 | TABLERO DE TRABAJO Y SINCRONIZACIÓN TRANSACCIONAL
**Categoría:** Tablero Interactivo y Sincronización | **Tiempo:** 08:00 - 09:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Flujo Operativo de 4 Columnas:**
  - **Por Iniciar:** Tarea agendada pendiente de salida a terreno.
  - **En Proceso:** Cuadrilla ejecutando obras en el barrio.
  - **En Espera:** Pausada por insumos o respuesta de terceros.
  - **Realizado:** Obra concluida con evidencia fotográfica adjunta.
- **Sincronización Bidireccional Transaccional:**
  - Al cambiar el estado de un compromiso en el tablero, la entidad `Gestion` asociada actualiza su estado de inmediato en MySQL bajo `@transaction.atomic`, garantizando cero discrepancias entre áreas.

**Pantallazo Real Incorporado:** `06_tubo_resumen.png` (Tablero y resumen del Tubo de Trabajo con estados).

---

## DIAPOSITIVA 10 | MÓDULO DE GESTOR SOCIAL: TRAMITACIÓN MULTI-ETAPA
**Categoría:** Atención Social y Casos de Vulnerabilidad | **Tiempo:** 09:00 - 10:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Atención Rigurosa de Familias Vulnerables:**
  - Gestión de subsidios de emergencia, mediaguas, canastas y ayudas técnicas para vecinos en situación de necesidad manifiesta.
- **Protocolo Multi-Fase Estandarizado:**
  1. **Recepción:** Ingreso de demanda vecinal y acreditación RSH.
  2. **Visita Domiciliaria:** Agendamiento de inspección en terreno del asistente social con georreferenciación.
  3. **Informe Socioeconómico:** Justificación técnica del caso.
  4. **Dictamen y Entrega:** Resolución fundada y acta firmada.
- **Protección de Datos:** Confidencialidad estricta conforme a Ley 19.628.

**Pantallazo Real Incorporado:** `07_gestor_social.png` (Módulo de Gestor Social y fichas de ayuda comunitaria).

---

## DIAPOSITIVA 11 | BASE DE DATOS RELACIONAL Y MODELO MER (3FN)
**Categoría:** Ingeniería de Datos y Normalización | **Tiempo:** 10:00 - 11:00 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Normalización Estricta en 3FN:**
  - 18 tablas relacionales que eliminan redundancias y dependencias transitivas entre entidades geográficas, vecinales y operativas.
- **Integridad Referencial y Restricciones:**
  - Relaciones maestras protegidas con `PROTECT` (impide eliminación accidental de registros en auditorías).
  - Restricciones de unicidad en RUT, códigos de gestión y combinación (funcionario, meta, trimestre).
- **Optimización mediante Índices:**
  - Columnas indexadas con `db_index=True` para respuestas en milisegundos en dashboards comunales.

**Elemento Visual:** Diagrama Entidad-Relación oficial: `MER.png`.

---

## DIAPOSITIVA 12 | ASIGNACIÓN DE METAS Y REGLAS DE PONDERACIÓN
**Categoría:** Evaluación Institucional y Cálculo de Metas | **Tiempo:** 11:00 - 11:45 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Regla de Oro: Sumatoria de Ponderaciones <= 100%:**
  - La suma de ponderaciones asignadas a un funcionario debe ser exactamente igual a 100%. Si un supervisor ingresa una asignación con suma acumulada > 100%, el sistema bloquea con `ValidationError`.
- **Validaciones Obligatorias de Negocio:**
  - **Meta Cuantitativa Positiva:** Exige un valor estrictamente mayor a 0.
  - **Vigencia Trimestral:** Solo permite asignación en períodos activos.
- **Fórmulas Matemáticas Oficiales:**
  $$\text{Avance } (\%) = \min\left(100, \left(\frac{\text{Evidencias Aprobadas}}{\text{Meta}}\right) \times 100\right) \quad\Big|\quad \text{Cumplimiento} = \sum_{i=1}^n \left(\text{Avance}_i \times \frac{P_i}{100}\right)$$

**Pantallazo Real Incorporado:** `08_metas_asignaciones.png` (Asignación y porcentaje ponderado de metas a funcionarios).

---

## DIAPOSITIVA 13 | BANDEJA DE EVIDENCIAS Y DICTAMEN SUPERVISOR
**Categoría:** Auditoría Probatoria y Dictamen Supervisor | **Tiempo:** 11:45 - 12:30 | **Expositor:** Álvaro Obregón / Emanuel Román

### Contenido de la Diapositiva:
- **Flujo de Auditoría de Terreno:**
  - Toda labor realizada por cuadrillas exige subir un archivo probatorio (fotografía de obra, acta vecinal o informe técnico).
- **Dictamen Obligatorio del Supervisor:**
  - **Aprobar:** Valida la labor realizada e incrementa la meta cuantitativa en +1.
  - **Devolver:** Exige subsanación con observación obligatoria; el funcionario sobreescribe el archivo sin duplicar registros.
  - **Rechazar:** Desestima la evidencia por inconsistencia técnica.
- **Evidencias Cualitativas:** Aportan soporte normativo sin distorsionar el cálculo numérico de la meta.

**Pantallazo Real Incorporado:** `10_bandeja_evidencias.png` (Bandeja de evidencias probatorias con opciones de dictamen).

---

## DIAPOSITIVA 14 | CUADRO DE MANDO EJECUTIVO, SEMÁFORO COMUNAL Y SWAGGER
**Categoría:** Business Intelligence e Interoperabilidad | **Tiempo:** 12:30 - 13:30 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Semáforo Comunal Institucional:**
  - **VERDE:** Cumplimiento ponderado $\ge 75\%$.
  - **AMARILLO:** Cumplimiento entre $50\%$ y $74.9\%$.
  - **ROJO:** Cumplimiento crítico inferior al $50\%$.
- **Interoperabilidad con API RESTful:**
  - Autenticación moderna con tokens SimpleJWT (Access + Refresh).
  - Documentación viva Swagger UI OpenAPI 3.0 en `/api/swagger/`.
  - **Serializadores Diferenciados:** Enmascaramiento de datos personales de vecinos para operadores según Ley N° 19.628.

**Pantallazo Real Incorporado:** `09_semaforo_metas.png` (Resultados y Semáforo Comunal en tiempo real).

---

## DIAPOSITIVA 15 | DESPLIEGUE EN AWS, TESTING Y CONCLUSIONES
**Categoría:** Calidad Certificada y Cierre de la Exposición | **Tiempo:** 13:30 - 15:00 | **Expositor:** Todo el Equipo

### Contenido de la Diapositiva:
- **Despliegue Productivo en AWS EC2 (Operativo al 100%):**
  - Ubuntu Server 22.04 LTS en IP `http://3.213.246.194/` (Puerto estándar HTTP 80).
  - Pila: Nginx (Reverse Proxy) + Gunicorn (WSGI Daemon) + MySQL 8.0.
- **Certificación de Pruebas Automatizadas (`test_suite.py`):**
  - 12 casos de prueba críticos (autenticación, validación ponderación >100%, tokens criptográficos, dictamen y aislamiento territorial): **100% APROBADOS (0 Fallos)**.
- **Hoja de Ruta (Mejora Continua):**
  - P1: Caché Redis | P2: Notificaciones WhatsApp | P3: PWA Rural.
- **Cierre y Demostración:**
  - El sistema se encuentra 100% operativo en AWS. Quedamos a su entera disposición para la ronda de preguntas y la demostración práctica posterior.

```
+---------------------------------------------------------------------------------------------------------+
|                  ¡MUCHAS GRACIAS POR SU ATENCIÓN!                                                       |
|                                                                                                         |
|       SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — MUNICIPALIDAD DE LA SERENA                               |
|       Emanuel Román Serón  |  Benjamín Antipa  |  Álvaro Obregón                                        |
|                                                                                                         |
|       Quedamos a su disposición para la ronda de preguntas y la demostración práctica en AWS           |
+---------------------------------------------------------------------------------------------------------+
```
