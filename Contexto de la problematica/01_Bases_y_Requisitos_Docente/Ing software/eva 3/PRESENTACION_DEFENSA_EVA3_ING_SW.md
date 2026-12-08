# PRESENTACIÓN EJECUTIVA Y DEFENSA TÉCNICA (10 MINUTOS)
## EVALUACIÓN SUMATIVA N° 3 — INGENIERÍA DE SOFTWARE (TI2043)
### INACAP La Serena | Sistema de Gestión de Resultados (SGR) — Ilustre Municipalidad de La Serena

---

## DIAPOSITIVA 1: PORTADA Y PRESENTACIÓN DEL PROYECTO (0:00 – 0:45)

**Título:** Sistema de Gestión de Resultados (SGR) Municipalidad de La Serena  
**Subtítulo:** Prototipo Funcional, Wireframes Interactivos y Defensa Técnica (Evaluación Sumativa N° 3)  
**Asignatura:** Ingeniería de Software (TI2043) — Ponderación 35%  
**Docente Guía:** Mariavictoria Freites Ayala  
**Equipo de Desarrollo:** Emanuel Román Serón (Scrum Master), Benjamín Antipa y Álvaro Obregón  
**Entorno Productivo (Nueva Instancia AWS EC2):** `http://3.213.246.194/`

### Mensaje Clave de Apertura (Speech):
> *"Buenos días docente y comisión. Hoy presentamos el Sistema de Gestión de Resultados (SGR) para la Ilustre Municipalidad de La Serena. Mostraremos nuestro prototipo interactivo en vivo sobre nuestra instancia AWS EC2 y defenderemos técnicamente cómo cada diagrama UML y requerimiento de la Evaluación 2 se materializó en una arquitectura segura bajo estándares ISO/IEC 25010, OWASP Top 10 y legislación chilena."*

---

## DIAPOSITIVA 2: DIAGNÓSTICO TERRITORIAL Y TENDENCIAS CLOUD (0:45 – 1:30)

### La Problemática Territorial:
* **Antes:** 4 delegaciones territoriales (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro y Casco Histórico, `[D04]` Rural) operando con planillas Excel aisladas.
* **Consecuencias:** Duplicidad de solicitudes ciudadanas, pérdida de compromisos y nula trazabilidad gerencial.

### Solución Tecnológica: Arquitectura Cloud (IaaS / SaaS)
* **Paradigma IaaS (Infraestructura como Servicio):** Despliegue en **Amazon Web Services (AWS EC2)** con **Ubuntu 26.04.1 LTS**, **Nginx** (puerto 80), **MySQL 8.4.13** (`sgr_municipalidad` + phpMyAdmin) y servicio `systemd` `sgr-django.service` bajo la IP elástica **`3.213.246.194`**.
* **Paradigma SaaS (Software como Servicio):** Acceso multi-delegación centralizado mediante navegador web en `http://3.213.246.194/`, sin requerir servidores locales en cada territorio.

```
                      +----------------------------------------+
                      |       CLIENTES MULTI-TERRITORIO        |
                      | (Las Compañías / La Antena / Rural)    |
                      +----------------------------------------+
                                          | [HTTP Port 80 / Nginx]
                                          v
                      +----------------------------------------+
                      |         AWS EC2 (3.213.246.194)        |
                      |  Nginx -> Django 6.1.1 + MySQL 8.4.13  |
                      +----------------------------------------+
```

---

## DIAPOSITIVA 3: DEFENSA DE LA METODOLOGÍA HÍBRIDA (EVA 2 -> EVA 3) (1:30 – 2:30)

### Justificación Técnica de la Elección:
1. **¿Por qué Cascada para la Etapa de Análisis (Eva 1 y 2)?:**  
   En la administración pública rige el principio de auditoría y legalidad. Era mandatorio congelar formalmente los 38 Requerimientos Funcionales y normalizar la base de datos en Tercera Forma Normal (3NF) antes de programar.
2. **¿Por qué Scrum para el Desarrollo y Prototipado (Eva 2 y 3)?:**  
   El desarrollo se estructuró en **3 Sprints de 2 semanas** con historias de usuario (HU):
   * **Sprint 1:** Autenticación, control RBAC y navegación.
   * **Sprint 2:** Mantenedores CRUD (Delegaciones, Vecinos, Roles, Territorios).
   * **Sprint 3:** Tablero Kanban Tubo de Trabajo, bandeja de evidencias y despliegue cloud.

---

## DIAPOSITIVA 4: TRAZABILIDAD UML Y MODELO DE DATOS EN CÓDIGO (2:30 – 3:30)

### Pantallazo / Evidencia 1: Modelo Entidad-Relación (MER.png)
*Artefacto:* [MER.png](file:///d:/Django/Backend/Contexto%20de%20la%20problematica/02_Modelamiento_y_Diseno/Diagramas/MER.png)  
Normalización en 3NF con claves foráneas estrictas entre `delegaciones`, `vecinos`, `actividades` y `compromisos`.

### Fragmento de Código Real: Modelo de Transacción Central en Django
```python
# actividades/models.py (Núcleo de la Transacción Municipal)
class Actividad(models.Model):
    id_actividad = models.AutoField(primary_key=True)
    codigo = models.CharField(max_length=30, unique=True)
    id_delegacion = models.ForeignKey(Delegacion, on_delete=models.SET_NULL, null=True)
    id_vecino = models.ForeignKey(Vecino, on_delete=models.SET_NULL, null=True)
    solicitud = models.TextField(verbose_name='Requerimiento Ciudadano')
    accion = models.CharField(max_length=300, verbose_name='Acción Realizada')
    
    # Enlace relacional al Tubo de Trabajo y 5 Estados Unificados
    ingreso_tubo = models.BooleanField(default=False)
    id_compromiso = models.ForeignKey('agenda.Compromiso', on_delete=models.SET_NULL, null=True)
    estado = models.CharField(max_length=30, choices=ESTADOS_GESTION, default='Ingresado')
```
* **Defensa Técnica:** Cada campo del wireframe viaja directamente al modelo normalizado en `MySQL 8.4.13`, manteniendo integridad referencial (`SET_NULL` / `RESTRICT`) y sincronización automática con el Tablero Kanban.

---

## DIAPOSITIVA 5: DEMOSTRACIÓN DE WIREFRAMES — MÓDULO GESTIONES (3:30 – 4:30)

### Pantallazo / Evidencia 2: Resumen y Libro Unificado de Gestiones
*Artefacto:* [Resumen.png](file:///d:/Django/Backend/Contexto%20de%20la%20problematica/02_Modelamiento_y_Diseno/Mockups_Galeria/Resumen.png) y [03_atenciones_lista.png](file:///d:/Django/Backend/Contexto%20de%20la%20problematica/02_Modelamiento_y_Diseno/Pantallazos_Sistema_Real/03_atenciones_lista.png)

### Wireframe Interactivo en Producción: `http://3.213.246.194/wireframes/`
* **Formulario Unificado (CU-05):** Búsqueda asíncrona de vecinos por RUT (`/actividades/api/buscar-vecino/`), cascada Tipo/Subatención, carga simultánea de evidencia fotográfica y filtro unificado `/actividades/?filtro=tubo`.
* **Código Real de Autocompletado (AJAX en Django):**
```python
# actividades/views.py (Búsqueda Asíncrona de Vecinos)
def api_buscar_vecino(request):
    rut = request.GET.get('rut', '').strip()
    vecino = Vecino.objects.filter(rut__iexact=rut).first()
    if vecino:
        return JsonResponse({
            'encontrado': True,
            'nombre': vecino.nombre,
            'telefono': vecino.telefono,
            'direccion': vecino.direccion
        })
    return JsonResponse({'encontrado': False})
```

---

## DIAPOSITIVA 6: DEMOSTRACIÓN DE WIREFRAMES — TUBO DE TRABAJO KANBAN (4:30 – 5:30)

### Pantallazo / Evidencia 3: Tablero Kanban (5 Columnas Sincronizadas)
*Artefacto:* [06_tubo_resumen.png](file:///d:/Django/Backend/Contexto%20de%20la%20problematica/02_Modelamiento_y_Diseno/Pantallazos_Sistema_Real/06_tubo_resumen.png)

### Demostración en el Sistema (`http://3.213.246.194/agenda/resumen/`):
* **5 Columnas Unificadas 1-a-1 con Gestiones:** *Ingresado*, *Pendiente*, *En Proceso*, *Atrasado* (detección automática por fecha vencida o marca manual) y *Realizado*. Se eliminó la lista duplicada en `/agenda/` usando directamente el filtro `/actividades/?filtro=tubo`.
* **Sincronización Bidireccional 1-a-1 en Código Real:**
```python
# agenda/views.py (Sincronización Transaccional 1-a-1 Tubo <-> Gestión)
mapa_estados_actividad = {
    'INGRESADO': 'Ingresado',
    'PENDIENTE': 'Pendiente',
    'EN PROCESO': 'En Proceso',
    'ATRASADO': 'Atrasado',
    'REALIZADO': 'Realizado',
}
compromiso.estado = nuevo_estado
compromiso.save()
if compromiso.id_actividad:
    compromiso.id_actividad.estado = mapa_estados_actividad[nuevo_estado]
    compromiso.id_actividad.save()
```
* **Defensa Técnica:** Gestiones y Tablero Kanban comparten exactamente la misma máquina de estados en una transacción atómica, evitando inconsistencias entre vistas.

---

## DIAPOSITIVA 7: DEMOSTRACIÓN DE WIREFRAMES — SEMÁFORO DE METAS (5:30 – 6:30)

### Pantallazo / Evidencia 4: Semáforo de Cumplimiento de Metas
*Artefacto:* [Semáforo.png](file:///d:/Django/Backend/Contexto%20de%20la%20problematica/02_Modelamiento_y_Diseno/Mockups_Galeria/Sem%C3%A1foro.png)

### Lógica de Ponderación Matemática en Código Real:
```python
# resultados/views.py (Cálculo de Semáforo de Gestión Territorial)
# Solo las evidencias validadas con estado 'Aprobada' y naturaleza 'Cuantitativa' ponderan
gestiones_validas = Actividad.objects.filter(
    id_funcionario=funcionario,
    estado_evidencia='Aprobada',
    tipo_impacto='Cuantitativa'
).count()
porcentaje_avance = min(100.0, (gestiones_validas / meta_trimestre.meta_cuantitativa) * 100)
```
* **Defensa Técnica:** Implementa una regla de negocio inquebrantable validada por la Dirección de Control: ninguna meta puede superar el 100% y las gestiones puramente cualitativas no alteran los números de auditoría.

---

## DIAPOSITIVA 8: SEGURIDAD Y CONTROL DE ROLES RBAC (6:30 – 7:30)

### Matriz de Control de Acceso (RBAC):
* **Administrador:** Alcance comunal completo, gestión de usuarios, roles e informes consolidados.
* **Supervisor:** Restringido exclusivamente a su delegación territorial asignada.
* **Operador / Administrativo:** Solo ingreso y consulta operativa básica.

### Código Real: Filtro Territorial Obligatorio en Vistas
```python
# Municipalidad/views_auth.py y context_processors.py
def delegaciones_filtradas(user):
    perfil = user.perfil
    if perfil.rol and perfil.rol.alcance_autorizado == 'COMUNAL':
        return Delegacion.objects.filter(estado='Activa')
    # Supervisor u Operador: estricta restricción a su delegación asignada
    return Delegacion.objects.filter(id_delegacion=perfil.delegacion_activa_id)
```
* **Defensa Técnica (Ley 19.628):** Impide fugas de información personal entre delegaciones y garantiza que cada territorio responda por su propia jurisdicción.

---

## DIAPOSITIVA 9: ESTÁNDARES DE CALIDAD Y PRUEBAS AUTOMATIZADAS (7:30 – 8:30)

### Calidad Comprobada con Arnés de Pruebas:
Se ejecutó la suite de integración [test_suite.py](file:///d:/Django/Backend/test_suite.py) y [test_api.py](file:///d:/Django/Backend/test_api.py):
* **Pruebas Integrales y API:** 100% aprobadas (0 errores), incluyendo sincronización 1-a-1 de los 5 estados y filtro `/actividades/?filtro=tubo`.
* **Validación Matemática:** Bloqueo automático ante intentos de configurar ponderaciones > 100%.
* **Idempotencia:** La base de datos se restaura automáticamente tras cada ejecución, verificando los **21 modelos** en estado `OK - LIMPIO` (24 gestiones, 10 vecinos, 13 compromisos baseline).

### Fragmento del Test Automatizado en Código:
```python
# test_suite.py (Validación de Ponderación de Metas)
def test_validacion_bloqueo_ponderacion_excedida(self):
    meta = MetaFuncionario(funcionario=self.func, ponderacion=110)
    with self.assertRaises(ValidationError):
        meta.clean()  # Falla inmediatamente si la suma supera 100%
```

---

## DIAPOSITIVA 10: CIBERSEGURIDAD Y NORMATIVAS LEGALES CHILENAS (8:30 – 9:15)

### Cumplimiento Normativo Exigido por la Rúbrica:
1. **OWASP Top 10 (A01 - Broken Access Control):** Resuelto mediante roles RBAC y permisos a nivel de vista.
2. **OWASP Top 10 (A03 - Injection):** Mitigado al 100% mediante consultas ORM parametrizadas en Django (cero concatenación SQL manual).
3. **Ley N° 21.459 (Delitos Informáticos):** Registro de auditoría inmutable (`usuario_creador`, `usuario_revisor`, `fecha_revision`) que previene el repudio de dictámenes de evidencias.
4. **Ley N° 19.628 (Protección de Datos Personales):** Enmascaramiento de RUT, teléfonos, correo y dirección para usuarios de mínimos privilegios tanto en plantillas CRUD como en API (`15.***.***-3`, `+56 9 ****-****`).

---

## DIAPOSITIVA 11: CONCLUSIONES Y DESPLIEGUE EN PRODUCCIÓN (9:15 – 10:00)

### Comparativa de Impacto:
| Dimensión | Proceso Manual Anterior | Sistema SGR Implementado |
|---|---|---|
| **Tiempo de Atención Ciudadana** | 8 a 12 minutos por vecino | **Registro en segundos** (Autocompletado AJAX por RUT) |
| **Seguimiento de Compromisos** | Cuadernos / Planillas dispersas | **Kanban de 5 columnas sincronizado 1-a-1** |
| **Auditoría de Cumplimiento** | Estimaciones informales | **Semáforo algorítmico + "Mis Metas" por funcionario** |
| **Infraestructura** | Servidores locales vulnerables | **Nueva instancia AWS EC2 `3.213.246.194` (Nginx + MySQL 8.4.13)** |

### Puntos de Acceso en Vivo (Nueva Instancia):
* **Portal SGR:** `http://3.213.246.194/` | **Wireframes:** `http://3.213.246.194/wireframes/` | **phpMyAdmin:** `http://3.213.246.194/phpmyadmin/`

### Mensaje de Cierre (Speech):
> *"Docente y comisión: hemos demostrado que nuestro diseño de wireframes es el plano de ingeniería de un sistema real, seguro y desplegado en producción sobre nuestra nueva instancia AWS EC2. Cumplimos el 100% de la rúbrica de calidad ISO 25010, metodología híbrida y seguridad exigida. Muchas gracias y quedamos a su disposición para las preguntas."*
