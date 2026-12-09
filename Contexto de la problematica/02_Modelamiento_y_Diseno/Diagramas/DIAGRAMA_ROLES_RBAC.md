# Diagrama de Roles y Control de Acceso Basado en Roles (RBAC)

**Proyecto:** Sistema de Gestión de Resultados (SGR) — Ilustre Municipalidad de La Serena  
**Implementación real en código:** [organizacion/models.py](file:///d:/Django/Backend/organizacion/models.py), [Municipalidad/context_processors.py](file:///d:/Django/Backend/Municipalidad/context_processors.py), [Municipalidad/views_mantenedores.py](file:///d:/Django/Backend/Municipalidad/views_mantenedores.py), [api/permissions.py](file:///d:/Django/Backend/api/permissions.py) y [api/serializers.py](file:///d:/Django/Backend/api/serializers.py).

## 1. Arquitectura Visual RBAC (Mermaid)

```mermaid
flowchart TB
    USR["Usuario Autenticado<br/>(auth.User + PerfilUsuario)"] --> AUTH{"Capa de Autorizacion<br/>@login_required / JWT Bearer"}

    AUTH --> G1["NIVEL 1: Grupo Django Administrador<br/>Rol: ROL-ADM (Administrador General) + superuser<br/>Alcance: COMUNAL (Todas las delegaciones D01-D04)"]
    AUTH --> G2["NIVEL 2: Grupo Django Supervisor<br/>Roles: ROL-COORD, ROL-DEL, ROL-VERIF<br/>Alcance: Delegacion Asignada / Coordinacion"]
    AUTH --> G3["NIVEL 3: Grupo Django Administrativo<br/>Roles: ROL-OPE, ROL-GES, ROL-TER, ROL-DIS<br/>Alcance: Personal + Minimos Privilegios"]

    G1 --> P1["Permisos Web y API:<br/>- 9 Mantenedores CRUD (incl. Usuarios y Roles)<br/>- Django Admin (/admin/) y cambio libre de delegacion<br/>- Gestiones globales, Kanban (mueve todo) y Evidencias<br/>- Metas SGR completas + Exportacion Excel<br/>- API CRUD completo y datos sensibles sin censura"]

    G2 --> P2["Permisos Web y API:<br/>- 7 Mantenedores CRUD operativos (sin Usuarios/Roles)<br/>- Bandeja de Evidencias (Aprobar / Rechazar / Info)<br/>- Metas SGR: Semaforo, Asignacion, Tablero, Informe<br/>- Kanban de su delegacion<br/>- BLOQUEADO: Usuarios, Roles, Admin y escritura Delegaciones API"]

    G3 --> P3["Permisos Web y API:<br/>- Nueva Gestion (c/ evidencia simultanea y RUT AJAX)<br/>- Libro de Gestiones y /actividades/?filtro=tubo (propios)<br/>- Tablero Kanban: solo mueve tarjetas propias<br/>- Mis Metas y Mi Ficha SGR (/resultados/)<br/>- BLOQUEADO: Mantenedores CRUD y dictamen evidencias<br/>- PRIVACIDAD (Ley 19.628): Datos sensibles ocultos/enmascarados"]

    P1 --> RES[("Recursos Protegidos:<br/>organizacion | actividades | agenda | resultados | /api/v1/")]
    P2 --> RES
    P3 --> RES
```

## 2. Matriz Detallada de Roles Institucionales (`organizacion.Rol`)

| Código Rol | Nombre del Rol | Alcance Autorizado | Grupo Django Asignado | Capacidades Principales |
| :--- | :--- | :--- | :--- | :--- |
| `ROL-ADM` | Administrador General | `COMUNAL` | `Administrador` | Control total de los 9 CRUDs, Usuarios, Roles, Django Admin, Kanban completo, API sin censura. |
| `ROL-COORD` | Coordinador Municipal | `COMUNAL` | `Supervisor` | Monitoreo transversal de metas SGR, informes ejecutivos, supervisión de delegaciones. |
| `ROL-DEL` | Delegado Municipal | `DELEGACION` | `Supervisor` | Jefatura territorial de su delegación, metas locales, mantenedores operativos (sin Usuarios/Roles). |
| `ROL-VERIF` | Verificador Técnico | `DELEGACION` | `Supervisor` | Revisión, aprobación y rechazo formal de evidencias fotográficas (`EVI-YYYYMMDD-XXXX`). |
| `ROL-OPE` | Funcionario Operador | `DELEGACION` | `Administrativo` | Atención ciudadana y gestiones propias; en Kanban solo mueve sus tarjetas; datos sensibles protegidos. |
| `ROL-GES` | Gestor Social | `DELEGACION` | `Administrativo` | Atención y seguimiento multi-etapa de casos sociales propios; consulta `Mis Metas`. |
| `ROL-TER` | Gestor Territorial | `DELEGACION` | `Administrativo` | Registro de operativos en terreno y vinculación vecinal propia; mínimos privilegios. |
| `ROL-DIS` | Gestor de Discapacidad e Inclusión | `DELEGACION` | `Administrativo` | Atención especializada e inclusión comunal de casos asignados; mínimos privilegios. |

## 3. Reglas de Privacidad y Seguridad por Capa

1. **Capa Web (`views_mantenedores.py`, `context_processors.py`)**:
   - `es_admin(user)` habilita `Usuarios`, `Roles` y selección global `TODAS` las delegaciones.
   - `es_admin_o_coord(user)` habilita mantenedores operativos, asignación de metas y validación de evidencias.
   - Usuarios `Administrativo` reciben filtro `Q(usuario_creador=user) | Q(id_responsable=funcionario)` y ocultamiento de datos sensibles de contacto/domicilio de vecinos conforme a la **Ley N° 19.628**.
2. **Capa API REST (`api/permissions.py`, `api/serializers.py`)**:
   - `IsAdminOrReadOnly` permite lectura (`GET`) a cualquier autenticado JWT y restringe `POST/PUT/PATCH/DELETE` en `/api/v1/delegaciones/` al grupo `Administrador`.
   - Serializadores diferenciados (`*AdminSerializer` vs `*OperadorSerializer`) remueven u ocultan campos sensibles (`rut`, `telefono`, `correo`, `direccion`) para operadores con mínimos privilegios.
