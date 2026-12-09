# 1. INTRODUCCIÓN Y ACCESO AL SISTEMA

El presente Manual de Usuario describe paso a paso la operación del **Sistema de Gestión de Resultados (SGR)** de la **Ilustre Municipalidad de La Serena** en su versión final desplegada en producción (`http://3.213.246.194/`). La plataforma adapta sus menús, tableros y permisos de datos según el perfil asignado a cada funcionario (`Administrador`, `Supervisor` o `Administrativo`).

## 1.1 Requisitos para Operar el Sistema

- Navegador web actualizado (Google Chrome, Microsoft Edge o Mozilla Firefox) desde computador o dispositivo móvil.
- Cuenta institucional activa (nombre de usuario o correo `@correo.cl` / institucional asignado por el Administrador).

## 1.2 Inicio de Sesión y Recuperación de Contraseña

1. Ingresar desde el navegador a `http://3.213.246.194/login/`.
2. Digitar el **Usuario o Correo Institucional** y la **Contraseña asignada**.
3. Presionar **Ingresar al Sistema**.

![Figura 1: Pantalla oficial de inicio de sesión del SGR (http://3.213.246.194/login/).](capturas_finales/01_login.png)

Si olvidó su contraseña:
1. Hacer clic en **¿Olvidó su contraseña? Recupérela aquí** (`/recuperar/`).
2. Ingresar el correo registrado y presionar **Enviar Código de Verificación**.
3. Revisar el buzón de correo para obtener el **código numérico de 6 dígitos** (vigencia de 15 minutos, máximo 3 intentos) o utilizar el enlace de un solo uso con token criptográfico.
4. Ingresar el PIN en `/recuperar/validar/` y definir una nueva contraseña en `/recuperar/nueva-clave/`.

![Figura 2: Flujo de recuperación de contraseña con código de verificación al correo.](capturas_finales/02_recuperar_clave.png)

[[PAGEBREAK]]

# 2. OPERACIÓN POR PERFIL: ADMINISTRADOR (`ROL-ADM`)

El perfil **Administrador** posee alcance comunal sobre todas las delegaciones (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro y Casco Histórico, `[D04]` Rural) y acceso total a los 9 mantenedores CRUD.

## 2.1 Dashboard Comunal y Selector de Delegación

1. Al iniciar sesión visualizará el **Dashboard Administrador** con métricas consolidadas, estado del Tubo de Trabajo y distribución territorial.
2. En la barra superior derecha puede cambiar entre una delegación específica o seleccionar **Todas las Delegaciones** para consolidar la gestión comunal.

![Figura 3: Dashboard Administrador con selector de delegación comunal y KPIs operativos.](capturas_finales/03_dashboard_admin.png)

## 2.2 Mantenedores CRUD y Exportación a Excel

1. Acceder desde el menú superior **Mantenedores CRUD** (`/mantenedores/delegaciones/`).
2. Usar la sub-barra de navegación para administrar los **9 catálogos oficiales**: `Delegaciones`, `Roles`, `Usuarios`, `Ítems y Metas`, `Tipo Atención`, `Sub Atención`, `Vecinos`, `Territorios` y `Juntas Vecinos`.
3. Para crear un registro presionar **+ Agregar / Nuevo**, completar validaciones (ej. formato y dígito verificador de RUT) y guardar.
4. Para descargar reportes presionar **Exportar a Excel**, generando archivos `.xlsx` filtrados.

![Figura 4: Mantenedor CRUD de Vecinos con vista completa para perfil Administrador.](capturas_finales/09_mantenedor_vecinos_admin.png)

[[PAGEBREAK]]

# 3. OPERACIÓN POR PERFIL: SUPERVISOR / DELEGADO (`ROL-COORD`, `ROL-DEL`, `ROL-VERIF`)

El perfil **Supervisor** monitorea el cumplimiento de metas de su delegación, valida evidencias fotográficas y administra el seguimiento territorial sin acceso a creación de usuarios ni roles.

## 3.1 Dashboard Supervisor y Semáforo de Metas SGR

1. Al ingresar se despliega el **Dashboard Supervisor** acotado a su delegación autorizada.
2. Ingresar a **Metas SGR -> Semáforo General** (`/resultados/`) para revisar indicadores en **Óptimo (>= 80%)**, **Alerta (60% - 79.9%)** o **Crítico (< 60%)**.
3. En **Asignación de Metas** se definen metas cuantitativas trimestrales verificando que la suma de ponderadores del funcionario no supere el **100%**.

![Figura 5: Dashboard Supervisor acotado a su jurisdicción territorial.](capturas_finales/10_dashboard_supervisor.png)

![Figura 6: Semáforo de Cumplimiento de Metas SGR con clasificación por umbrales.](capturas_finales/08_semaforo_metas.png)

## 3.2 Bandeja de Evidencias Fotográficas y Dictamen

1. Ingresar a **Gestiones -> Evidencias** (`/actividades/evidencias/`).
2. Revisar cada registro (`EVI-YYYYMMDD-XXXX`) verificando la fotografía adjunta y el tipo de impacto (`Cuantitativa` o `Cualitativa`).
3. Emitir dictamen:
   - **Aprobada:** valida la gestión y, si es cuantitativa, incrementa el avance en la meta asignada.
   - **Requiere Información:** devuelve la evidencia al funcionario exigiendo observación obligatoria para su subsanación.
   - **Rechazada:** registra rechazo formal con observación sin alterar metas ni emitir alertas falsas de error.

![Figura 7: Bandeja de Evidencias y Verificación con tarjetas de resumen y filtros.](capturas_finales/07_bandeja_evidencias.png)

[[PAGEBREAK]]

# 4. OPERACIÓN POR PERFIL: FUNCIONARIO ADMINISTRATIVO (`ROL-OPE`, `ROL-GES`, `ROL-TER`, `ROL-DIS`)

El perfil **Administrativo** opera bajo principio de **mínimos privilegios**: registra gestiones y evidencias, visualiza su progreso en metas y consulta únicamente sus propios registros con datos sensibles protegidos.

## 4.1 Dashboard Administrativo y Consulta de "Mis Metas"

1. Al iniciar sesión verá accesos directos a **Nueva Gestión**, **Libro de Gestiones**, **Tablero Kanban**, **Mis Metas SGR** y **Mi Ficha SGR**.
2. En el propio Dashboard y desde **Mis Metas** (`/resultados/`) puede verificar el avance porcentual y puntaje ponderado obtenido en cada meta asignada.

![Figura 8: Dashboard Administrativo mostrando accesos rápidos y sección Mis Metas para el funcionario.](capturas_finales/11_dashboard_funcionario_mis_metas.png)

## 4.2 Registrar Gestión Unificada y Evidencia Simultánea

1. Ingresar a **Gestiones -> + Nueva Gestión** (`/actividades/nueva/`).
2. Seleccionar **Tipo de Atención** y **Sub Atención** (carga dependiente en cascada).
3. Digitar el **RUT del vecino**: si existe en el padrón, el sistema autocompleta los datos básicos.
4. Definir el estado inicial entre los **5 estados unificados**: `Ingresado`, `Pendiente`, `En Proceso`, `Atrasado` o `Realizado`.
5. Opcionalmente activar **¿Derivar al Tubo de Trabajo?** para generar folio `TUB-XXXXX` en el Kanban.
6. Opcionalmente adjuntar una **Evidencia Fotográfica** y observación en el mismo formulario y presionar **Guardar Gestión**.

![Figura 9: Formulario unificado de nueva gestión con derivación a Tubo y carga simultánea de evidencia.](capturas_finales/05_gestion_crear_evidencia.png)

## 4.3 Libro General de Gestiones y Filtro de Datos Protegidos

1. En **Gestiones** (`/actividades/`) el funcionario administrativo ve únicamente sus gestiones asignadas y creadas.
2. Los datos personales sensibles de contacto/domicilio permanecen protegidos para perfiles sin privilegios de administración.
3. Usar la pestaña **Derivadas al Tubo** (`/actividades/?filtro=tubo`) para listar en formato tabla todas las gestiones derivadas al tablero Kanban.

![Figura 10: Libro General de Gestiones con filtro por tipo, pestaña Derivadas al Tubo y estados.](capturas_finales/04_gestiones_lista.png)

![Figura 11: Vista del Libro de Gestiones para funcionario administrativo (alcance personal acotado).](capturas_finales/12_gestiones_funcionario_protegido.png)

## 4.4 Operación en el Tablero Kanban del Tubo de Trabajo

1. Acceder a **Tubo de Trabajo** (`/agenda/resumen/`).
2. El tablero muestra las **5 columnas sincronizadas 1-a-1 con Gestiones**: `1. Ingresados`, `2. Pendientes`, `3. En Proceso Active`, `4. Atrasadas / Vencidas` y `5. Realizadas`.
3. Para avanzar o retroceder una tarjeta propia, utilizar los botones de transición de estado de la tarjeta. El cambio actualiza automáticamente el estado de la Gestión vinculada (`GES`/`SOC`). Las tarjetas de otros funcionarios aparecen bloqueadas para edición.

![Figura 12: Tablero Kanban de 5 columnas sincronizado bidireccionalmente con el módulo de Gestiones.](capturas_finales/06_kanban_5_estados.png)

[[PAGEBREAK]]

# 5. INTEROPERABILIDAD API REST Y USO EN DISPOSITIVOS MÓVILES

## 5.1 Documentación Interactiva Swagger UI

Los usuarios técnicos o sistemas externos pueden consultar y probar los endpoints REST v1 protegidos por **JWT Bearer** en `http://3.213.246.194/api/docs/`.

![Figura 13: Documentación interactiva OpenAPI 3 / Swagger UI de la API RESTful SGR.](capturas_finales/13_api_swagger.png)

## 5.2 Adaptación Responsiva en Pantallas Móviles

Todas las vistas principales (Dashboard, Libro de Gestiones y Tablero Kanban) se adaptan automáticamente a pantallas de teléfono (`390×844 px`), reordenando barras, tarjetas KPI y desplazamiento horizontal de tablas/columnas.

![Figura 14: Vista móvil responsiva del Tablero Kanban (390×844 px).](capturas_finales/16_movil_kanban.png)
