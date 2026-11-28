# PRESENTACIÓN OFICIAL DE PROYECTO INTEGRADO (DIAPOSITIVAS)
## SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — ILUSTRE MUNICIPALIDAD DE LA SERENA
### EVALUACIÓN 3 UNIDAD 3 — DEFENSA DE 15 MINUTOS (FORMATO HORIZONTAL)

---

## DIAPOSITIVA 1 | PORTADA INSTITUCIONAL
**Categoría:** Identificación y Proyecto | **Tiempo:** 00:00 - 01:00

```
+---------------------------------------------------------------------------------------------------------+
| UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA                                                |
| ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES                                                   |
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

## DIAPOSITIVA 2 | CONTEXTO MUNICIPAL Y PROBLEMÁTICA TERRITORIAL
**Categoría:** Diagnóstico del Negocio | **Tiempo:** 01:00 - 02:00 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Territorio y Población:**
  - Más de 250.000 habitantes distribuidos en 6 delegaciones urbanas y rurales (La Antena, Las Compañías, Centro Histórico, La Pampa, Avenida del Mar, Rural Cordillera).
- **El Diagnóstico Crítico (Estado Anterior):**
  - **Aislamiento Operativo:** Las delegaciones funcionaban como islas de información desconectadas.
  - **Vulnerabilidad de Datos:** Registro manual en cuadernos de partes y planillas Excel locales, expuestos a extravío (Ley N° 19.628).
  - **Pérdida de Compromisos:** Las demandas vecinales recogidas en terreno no tenían seguimiento ni técnicos responsables asignados.
  - **Opacidad en Metas:** Imposibilidad de auditar las metas del Programa de Mejoramiento de la Gestión (PMG) con evidencias reales.
- **Objetivo Estratégico:** Centralizar la gestión municipal en una plataforma web y móvil empresarial construida sobre Django y MySQL, desplegada en producción en AWS.

**Elemento Visual:** Diagrama territorial comunal y mapa conceptual de dispersión geográfica.

---

## DIAPOSITIVA 3 | ARQUITECTURA FUNCIONAL: MÓDULOS DEL NEGOCIO
**Categoría:** Solución Integral | **Tiempo:** 02:00 - 03:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Los 5 Módulos Clave del Sistema:**
  1. **Atenciones Ciudadanas:** Registro de vecinos, tipificación por área y emisión de folios únicos (`ATC-XXXXX`).
  2. **Tubo de Trabajo (Kanban):** Seguimiento interactivo de compromisos en terreno con detección automática de atrasos.
  3. **Gestor Social:** Flujo especializado multi-etapa para ayudas sociales de emergencia e informes socioeconómicos.
  4. **Metas y Ponderaciones:** Motor de cálculo que evalúa avances trimestrales con tope estricto de ponderación al 100%.
  5. **Bandeja de Evidencias:** Repositorio auditable con flujo de dictamen supervisor (Aprobar, Devolver, Rechazar).
- **Flujo de Valor Municipal:** Desde la ventanilla vecinal hasta el reporte consolidado para el Concejo Municipal.

**Elemento Visual:** Captura real de interfaz: `Vista funcionario (Coor DISERCO).png` (Resumen de módulos y flujos operativos).

---

## DIAPOSITIVA 4 | EXPERIENCIA DE USUARIO, NAVEGACIÓN Y AISLAMIENTO
**Categoría:** UX / UI y Accesibilidad | **Tiempo:** 03:00 - 04:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Identidad Corporativa y Accesibilidad:**
  - Paleta cromática municipal: Azul Serena (`#1E3A8A`), Azul Marino (`#1A252F`), Verde Realizado (`#10B981`) y Rojo Alerta (`#AD0000`).
  - Tipografía sans-serif *Inter* de alta legibilidad; cumplimiento de accesibilidad **WCAG 2.1 Nivel AA**.
- **Ergonomía de Navegación:**
  - Sidebar lateral permanente segmentado por rol.
  - **Selector de Delegación Activa:** Conmutador en cabecera que permite al supervisor alternar entre su delegación local o activar la **Vista Consolidada Comunal (Todas)** en un clic.
- **Diseño Responsivo (Mobile-First):**
  - Adaptabilidad total para cuadrillas en terreno mediante smartphones y tablets con interfaz táctil optimizada.

**Elemento Visual:** Captura real de interfaz: `Resumen de la delegación.png` (Selector de delegación y paneles métricos).

---

## DIAPOSITIVA 5 | VENTANILLA ÚNICA DE ATENCIONES Y VALIDACIÓN DE RUT
**Categoría:** Lógica Operativa | **Tiempo:** 04:00 - 05:00 | **Expositor:** Benjamín Antipa

### Contenido de la Diapositiva:
- **Captura Ágil de Requerimientos:**
  - Registro de vecino, junta vecinal y georreferenciación territorial en menos de 90 segundos.
  - **Cascada Asíncrona AJAX:** Al seleccionar el `Tipo de Atención`, el selector de `Subatención` se puebla dinámicamente vía `/api/subatenciones-cascade/` sin recargar la página.
- **Validación Algorítmica de RUT Chileno (Módulo 11):**
  - Validación dual (cliente en JavaScript y servidor en `clean_rut()`).
  - Bloqueo inmediato ante RUTs con dígito verificador adulterado o formato inválido.

**Fragmento de Código Crítico:**
```python
def validar_rut_chileno(rut_str):
    rut_limpio = rut_str.replace(".", "").replace("-", "").upper()
    cuerpo, dv = rut_limpio[:-1], rut_limpio[-1]
    suma = sum(int(d) * m for d, m in zip(reversed(cuerpo), [2,3,4,5,6,7]*3))
    esperado = 11 - (suma % 11)
    dv_calculado = "K" if esperado == 10 else "0" if esperado == 11 else str(esperado)
    if dv != dv_calculado:
        raise ValidationError("RUT inválido según algoritmo Módulo 11.")
```

**Elemento Visual:** Captura real: `Vista funcionario (Apoyo Administrativo).png`.

---

## DIAPOSITIVA 6 | TUBO DE TRABAJO: TABLERO KANBAN INTERACTIVO
**Categoría:** Operación Territorial | **Tiempo:** 05:00 - 06:00 | **Expositor:** Benjamín Antipa / Álvaro Obregón

### Contenido de la Diapositiva:
- **Gestión Visual de Compromisos en Terreno:**
  - Cuatro columnas operativas: **Por Iniciar**, **En Proceso**, **En Espera** y **Realizado**.
  - Tarjetas interactivas con código `TUB-XXXXX`, técnico responsable, sector barrial y fecha límite.
- **Automatizaciones Clave:**
  - **Alerta de Atraso Automática:** Detección en tiempo real de `fecha_compromiso < hoy and estado != 'REALIZADO'`, destacando la tarjeta en rojo.
  - **Sincronización Transaccional Bidireccional:** Al mover una tarjeta en el Kanban, la `Gestion` asociada sincroniza su estado de inmediato en MySQL.

**Elemento Visual:** Captura real: `Tubo de trabajo (agenda colectiva).png` (Tablero Kanban con tarjetas y estados).

---

## DIAPOSITIVA 7 | MÓDULO DE GESTOR SOCIAL: PROTOCOLO MULTI-ETAPA
**Categoría:** Atención Vulnerable | **Tiempo:** 06:00 - 07:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Tramitación Rigurosa de Ayudas Sociales de Emergencia:**
  - Asistencia a familias en situación de vulnerabilidad extrema, subsidios de agua potable y materiales de vivienda.
- **Flujo Multi-Etapa Estandarizado:**
  1. **Recepción:** Ingreso de solicitud vecinal y revisión de Registro Social de Hogares (RSH).
  2. **Visita Domiciliaria:** Programación de inspección en terreno con georreferenciación.
  3. **Informe Socioeconómico:** Evaluación del asistente social con respaldo de ingresos.
  4. **Dictamen y Entrega:** Resolución administrativa fundada para entrega de la ayuda.
- **Cumplimiento Legal:** Protección de antecedentes personales sensibles según la Ley N° 19.628.

**Elemento Visual:** Captura real: `Vista funcionario (Gestor Social).png` (Ficha multi-etapa y visitas domiciliarias).

---

## DIAPOSITIVA 8 | BASE DE DATOS RELACIONAL Y MODELO DE DATOS (3FN)
**Categoría:** Ingeniería de Datos | **Tiempo:** 07:00 - 08:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Motor MySQL 8.0 y Normalización:**
  - 18 tablas relacionales estructuradas rigurosamente en **Tercera Forma Normal (3FN)**, eliminando redundancias y dependencias transitivas.
- **Integridad Referencial Estricta:**
  - Relaciones foráneas maestras protegidas con `on_delete=models.PROTECT` (impide borrado accidental de historiales en auditorías).
- **Optimización mediante Índices:**
  - Claves indexadas con `db_index=True` en `RUT`, `folio`, `estado` y `fecha_registro`.
- **Prevención de Inconsistencias:**
  - El porcentaje de avance no se almacena estático; se calcula en caliente mediante agregaciones del ORM (`Count`, `Sum`), garantizando consistencia absoluta.

**Elemento Visual:** Diagrama Entidad-Relación oficial: `MER.png`.

---

## DIAPOSITIVA 9 | REGLAS DE NEGOCIO: ALGORITMO DE METAS Y PONDERACIÓN
**Categoría:** Lógica Matemática | **Tiempo:** 08:00 - 09:00 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Regla Estricta de Asignación:**
  - La sumatoria de ponderaciones de las metas asignadas a un funcionario debe ser exactamente igual al 100%:
    $$\sum_{i=1}^n \text{Ponderación}_i = 100\% \quad \longrightarrow \quad \text{Bloqueo automático si } \sum > 100\%$$
- **Distinción de Evidencias:**
  - **Evidencia Cuantitativa Aprobada:** Incrementa el contador de la meta en +1.
  - **Evidencia Cualitativa Aprobada:** Aporta respaldo normativo sin alterar el porcentaje numérico.
- **Fórmula de Cumplimiento y Semáforo:**
  $$\text{Avance Meta}_i (\%) = \min\left(100, \left(\frac{\text{Evidencias Cuantitativas Aprobadas}}{\text{Meta Cuantitativa}}\right) \times 100\right)$$
  $$\text{Cumplimiento Funcionario} (\%) = \sum_{i=1}^n \left( \text{Avance Meta}_i \times \frac{\text{Ponderación}_i}{100} \right)$$
  $$\text{Semáforo Comunal} = \mathbf{Verde} \ge 75\% \quad\Big|\quad \mathbf{Amarillo} \in [50\%, 74.9\%] \quad\Big|\quad \mathbf{Rojo} < 50\%$$

**Fragmento de Código de Validación:**
```python
def clean(self):
    total = AsignacionMeta.objects.filter(funcionario=self.funcionario, activo=True).aggregate(s=Sum('ponderacion'))['s'] or 0
    if total + self.ponderacion > 100:
        raise ValidationError(f"La sumatoria total excede el 100% (suma proyectada: {total + self.ponderacion}%).")
```

---

## DIAPOSITIVA 10 | SEGURIDAD, CONTROL DE ACCESO (RBAC) Y TOKENS
**Categoría:** Ciberseguridad | **Tiempo:** 09:00 - 10:00 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Control de Acceso Basado en Roles (RBAC):**
  - **Administrador:** Control comunal total, configuración y mantenedores.
  - **Supervisor:** Dictamen de evidencias y monitoreo de su delegación asignada.
  - **Funcionario:** Operación de atenciones y visualización exclusiva de sus metas.
- **Aislamiento Multi-Tenant por Delegación:**
  - Procesador de contexto global (`context_processors.py`) que filtra automáticamente los QuerySets según la delegación de la sesión activa.
- **Recuperación Criptográfica por Token (Requisito Eva 3):**
  - Enlaces generados con `PasswordResetTokenGenerator`: codifican UID, hash de contraseña y expiración estricta a las 24 horas; invalidación unívoca tras su primer uso.
- **Mitigación OWASP:** Hashing PBKDF2 SHA-256 (600k iteraciones), CSRF tokens, ORM parametrizado contra SQLi y autoescape contra XSS.

**Elemento Visual:** Matriz de permisos por perfil y flujo criptográfico de recuperación.

---

## DIAPOSITIVA 11 | DESPLIEGUE EN PRODUCCIÓN EN LA NUBE DE AWS
**Categoría:** Arquitectura Cloud | **Tiempo:** 10:00 - 11:00 | **Expositor:** Emanuel Román

### Contenido de la Diapositiva:
- **Entorno Productivo en AWS EC2 (Cumplimiento de Condición Excluyente):**
  - Servidor: Ubuntu Server 22.04 LTS en AWS (Región `us-east-1`).
  - IP Elástica Pública: [http://3.213.246.194:8000/](http://3.213.246.194:8000/)
- **Pila Tecnológica de Producción:**
  - **Nginx:** Servidor web y reverse proxy; sirve archivos estáticos y media con compresión Gzip.
  - **Gunicorn:** Servidor de aplicaciones WSGI administrado como demonio `systemd` (`sgr.service`) con workers asíncronos.
  - **MySQL Server 8.0:** Base de datos relacional local asegurada con socket privado.
  - **Seguridad Cloud:** Variables de entorno aisladas (`.env` con `python-decouple`, `DEBUG=False`), Security Groups de AWS restringidos.

```
+─────────────────────────────────────────────────────────────────────────────+
|                          ARQUITECTURA CLOUD EN AWS                          |
|                                                                             |
|  [ Usuarios / Celulares ] ──HTTP──> [ AWS Security Group: Puertos 22/8000 ] |
|                                                    │                        |
|                                                    ▼                        |
|                                [ Nginx Reverse Proxy (Port 8000) ]           |
|                                      │                  │                   |
|                        Archivos Estáticos / Media     Socket UNIX           |
|                                      ▼                  ▼                   |
|                                [ /var/www/static ]   [ Gunicorn WSGI ]      |
|                                                         │                   |
|                                                         ▼                   |
|                                                  [ Django SGR Core ]        |
|                                                         │                   |
|                                                         ▼                   |
|                                                  [ MySQL 8.0 Server ]       |
+─────────────────────────────────────────────────────────────────────────────+
```

---

## DIAPOSITIVA 12 | TRABAJO COLABORATIVO Y METODOLOGÍA ÁGIL
**Categoría:** Metodología y Equipo | **Tiempo:** 11:00 - 11:45 | **Expositor:** Emanuel Román / Equipo

### Contenido de la Diapositiva:
- **Marco Ágil Scrum:** Sprints de 1 semana, planificación de entregas y ceremonias diarias.
- **Estrategia GitFlow en GitHub:** Repositorio oficial [https://github.com/iScreamyy6/Backend](https://github.com/iScreamyy6/Backend) con rama `main` protegida y ramas `feature/*`.
- **Distribución Equitativa del Trabajo (Trazabilidad Individual):**
  - **Emanuel Román Serón:** Arquitectura backend, modelos MySQL, seguridad RBAC, API REST, despliegue AWS y testing automatizado.
  - **Benjamín Antipa:** Maquetación responsiva Bootstrap 5, diseño UX/UI, Tablero Kanban, cascadas AJAX y validaciones de cliente.
  - **Álvaro Obregón:** Lógica matemática de metas, bandeja de evidencias, modelos de datos, integridad referencial y auditoría de calidad.

**Elemento Visual:** Historial de ramas GitFlow y métricas de commits semánticos en español.

---

## DIAPOSITIVA 13 | PROTOCOLO DE PRUEBAS AUTOMATIZADAS Y DISCREPANCIAS
**Categoría:** Calidad de Software | **Tiempo:** 11:45 - 12:45 | **Expositor:** Todo el Equipo

### Contenido de la Diapositiva:
- **Certificación de la Suite Automatizada (`test_suite.py`):**
  - 12 pruebas críticas ejecutadas: Login, Mantenedores, CRUD Vecinos/Territorios, Cascada AJAX, Folios ATC, Bloqueo de Ponderación >100%, Tokens criptográficos de un solo uso, Dictamen de Evidencias y Aislamiento Territorial.
  - **Resultado:** 100% de casos aprobados (0 fallos en la versión final desplegada).
- **Discrepancias Reales Documentadas y Resueltas:**
  - **Discrepancia 1:** `NameError: name 'Funcionario' is not defined` en `context_processors.py` (Línea 95) en el bloque de contingencia. *Solución:* Se importó `Funcionario` en la cabecera del archivo. Repetición: Aprobada al 100%.
  - **Discrepancia 2:** Desincronización de estados entre el Kanban (`CompromisoTubo`) y las Gestiones. *Solución:* Se implementó actualización transaccional bidireccional inmediata.

**Evidencia de Salida de Pruebas:**
```text
[OK] Ciclo Completo de Asignación de Metas verificado y 100% Funcional
[OK] Validación 1 Aprobada: Bloqueo exitoso de sumatoria de ponderaciones superior al 100%
[OK] Semáforo Comunal y Valor por Gestión verificado (+0.5% ponderado/gestión)
[OK] Token criptográfico generado, validado e invalidado tras primer uso
[OK] Bandeja de Evidencias OK: Dictamen cuantitativo incrementa meta (0 -> 1)
[EXITO COMPLETO EVALUACIÓN #3] 100% FUNCIONAL — BASE DE DATOS LIMPIA
```

---

## DIAPOSITIVA 14 | CUADRO DE MANDO EJECUTIVO Y SEMÁFORO COMUNAL
**Categoría:** Business Intelligence | **Tiempo:** 12:45 - 13:45 | **Expositor:** Álvaro Obregón

### Contenido de la Diapositiva:
- **Visualización en Tiempo Real para Autoridades:**
  - Cuadro de mando que consolida el desempeño territorial de las 6 delegaciones municipales.
- **Componentes del Dashboard:**
  - **Semáforo Comunal:** Indicador visual inmediato (Verde, Amarillo, Rojo) con porcentaje ponderado.
  - **Volumen de Atenciones:** Gráfico interactivo por tipo de requerimiento y sector barrial.
  - **Monitoreo del Tubo de Trabajo:** Tareas activas, completadas y alertas de compromisos atrasados.
- **Preparación de Demostración:** El sistema se encuentra 100% operativo en AWS ([http://3.213.246.194:8000/](http://3.213.246.194:8000/)), listo para la sesión de demostración práctica interactiva con la docente posterior a esta exposición.

**Elemento Visual:** Captura real: `Semáforo.png` (Semáforo comunal y cuadro de mando consolidado).

---

## DIAPOSITIVA 15 | CONCLUSIONES, MEJORA CONTINUA Y RONDA DE PREGUNTAS
**Categoría:** Cierre y Defensa | **Tiempo:** 13:45 - 15:00 | **Expositor:** Todo el Equipo

### Contenido de la Diapositiva:
- **Logros Alcanzados:**
  - 100% de cumplimiento de las bases técnicas, requerimientos de negocio y rúbrica de Proyecto Integrado.
  - Modernización efectiva de la Ilustre Municipalidad de La Serena: eliminación del papel y cuadernos, trazabilidad absoluta y rendición de cuentas transparente.
- **Hoja de Ruta (Mejora Continua Priorizada):**
  - **P1 (Alta):** Implementación de caché Redis para optimizar el cálculo del Semáforo Comunal.
  - **P2 (Media):** Notificaciones push y WhatsApp a vecinos sobre el estado de sus requerimientos.
  - **P3 (Media):** Firma electrónica avanzada en resoluciones del Gestor Social.
  - **P4 (Baja):** Aplicación móvil PWA con capacidades offline para funcionarios en sectores cordilleranos.
- **Agradecimientos:** Apertura a la ronda de preguntas individuales y posterior demostración en vivo.

```
+---------------------------------------------------------------------------------------------------------+
|                  ¡MUCHAS GRACIAS POR SU ATENCIÓN!                                                       |
|                                                                                                         |
|       SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — MUNICIPALIDAD DE LA SERENA                               |
|       Emanuel Román Serón  |  Benjamín Antipa  |  Álvaro Obregón                                        |
|                                                                                                         |
|       Quedamos a su entera disposición para la ronda de preguntas y la demostración práctica en AWS    |
+---------------------------------------------------------------------------------------------------------+
```
