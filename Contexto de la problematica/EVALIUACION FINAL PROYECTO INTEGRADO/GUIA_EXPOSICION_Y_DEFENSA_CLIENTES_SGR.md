# 1. PAUTA DE EXPOSICIÓN EN 10 MINUTOS (ORIENTADA AL CLIENTE MUNICIPAL)

## 1.1 Enfoque de Comunicación y Cumplimiento de la Estructura Oficial
La presentación final (`PRESENTACION_CLIENTES_PROYECTO_INTEGRADO_SGR.pdf`, 10 diapositivas) está estructurada exactamente con los **5 bloques exigidos en el correo oficial de la asignatura**, ajustada para completarse dentro del **límite estricto de 10 minutos**, con participación activa de los **3 integrantes** y lenguaje claro para autoridades o equipos municipales que no participaron en el desarrollo del código:
- **Lenguaje comprensible y profesional:** reemplazar jerga interna por beneficios municipales concretos (por ejemplo, explicar *"el sistema oculta automáticamente RUT, domicilio y teléfono a los perfiles operativos según la Ley N° 19.628"* en lugar de hablar solo de *"serializadores REST"*).
- **Datos ficticios verosímiles:** todos los ejemplos emplean nombres realistas (`Matías Rojas Tapia`, `Rodrigo Morales Araya`, `Camila Díaz Muñoz`, `Juana de Lourdes Rojas Pérez`) y metas trimestrales coherentes con la gestión municipal (*«Visitas domiciliarias y Ficha FIBE: 30 atenciones en el trimestre»*, *«Atención social y recepción de solicitudes: 45 atenciones en el trimestre»*).

## 1.2 Distribución Exacta del Tiempo (Total: `9 min 30 s` — Margen seguro `<= 10 min`)

| Bloque Oficial | Diapositivas | Expositor(es) | Tiempo | Mensaje Clave que Debe Quedar Claro |
| :--- | :---: | :--- | :---: | :--- |
| **1. Problema municipal** | **Slides 1 y 2** | **Emanuel Román Serón** | `1 min 30 s` | Qué dificultad tenían las 4 delegaciones (planillas sueltas, sin trazabilidad, metas sin evidencia conectada y datos vecinales expuestos) y por qué urgía resolverlo. |
| **2. Solución y usuarios** | **Slides 3, 4 y 5** | **Benjamín Antipa** | `2 min 00 s` | Qué permite hacer el SGR, quiénes lo usan (`Administrador`, `Supervisor/Delegado`, `Operador`) y qué mejora concreta aporta (autocompletado RUT, Tubo de 5 etapas, Semáforo y privacidad). |
| **3. Demostración en vivo (AWS)** | **Slide 6 + Navegador AWS** | **Emanuel + Benjamín** | `3 min 30 s` | **Un caso municipal representativo** en Las Compañías (`[D01]`): quién registra, cómo se sigue en el Tubo Kanban y dónde se consulta el resultado en Dashboard / Semáforo / Mis Metas (**sin recorrer todos los mantenedores**). |
| **4. Resultados, estado y mantención** | **Slides 7, 8 y 9** | **Álvaro Obregón** | `1 min 45 s` | Resultado relevante de pruebas (`0` fallos abiertos, paridad 5 estados y privacidad verificada), qué está operativo vs limitaciones pendientes (`HTTPS/SWAP`, `PDF multipágina`), normativas y Plan de Mantención con SLA. |
| **5. Cierre participativo** | **Slide 10** | **Los 3 Integrantes** | `0 min 45 s` | Qué tarea concreta facilita al funcionario/supervisor y qué decisión estratégica ayuda a tomar a los delegados y dirección municipal. |

[[PAGEBREAK]]

# 2. GUION PASO A PASO DE LA DEMOSTRACIÓN EN VIVO (3 MIN 30 S)

## 2.1 Verificación Obligatoria Antes de Entrar a Sala
1. **Confirmar que la instancia AWS EC2 está encendida** y que el enlace oficial abre sin demora (si AWS Academy asignó una nueva IP pública al iniciar el laboratorio, actualizar `ALLOWED_HOSTS` y tener abierta esa URL exacta).
2. **Dejar listas 2 ventanas del navegador al 100% de zoom:**
   - **Ventana Normal:** sesión iniciada como **Funcionario Operativo / Gestor Social** de Las Compañías (`mrojas` — *Matías Rojas Tapia*).
   - **Ventana Incógnito:** sesión iniciada como **Supervisor / Delegado** de Las Compañías (`rmorales` — *Rodrigo Morales Araya*) o Administrador (`admin`).
3. **Regla de oro del correo docente:** **NO recorrer los 9 mantenedores CRUD**. Mostrar **un único caso municipal representativo de principio a fin**, integrando el Tubo Kanban y el Dashboard/Semáforo.

## 2.2 Secuencia del Caso Representativo en Vivo

| Minuto | Quién Actúa en el Caso | Acción en Pantalla (Versión AWS) | Explicación Clara para la Municipalidad |
| :---: | :--- | :--- | :--- |
| **`0:00 - 1:00`** | **Gestor Social** (`Matías Rojas Tapia`, Las Compañías) | En la sesión de `Matías Rojas`, mostrar en 10 segundos su inicio con **Mis Metas**, abrir `+ Nueva Gestión`, escribir el RUT de la vecina **Juana de Lourdes Rojas Pérez** (se autocompleta), elegir atención social, estado `Ingresado`, activar **Derivar al Tubo**, adjuntar fotografía de respaldo y guardar. | *"Mostramos un caso real de Las Compañías: el gestor Matías Rojas atiende a doña Juana Rojas. Al digitar su RUT, el sistema reconoce su ficha sin duplicarla. En un solo paso registra la gestión, sube la foto de evidencia y la envía al Tubo de Trabajo, manteniendo protegidos los datos sensibles de otros vecinos."* |
| **`1:00 - 2:00`** | **Gestor Social** (`Matías Rojas Tapia`) | Ir a **Tubo de Trabajo** (`/agenda/resumen/`), ubicar la tarjeta recién derivada en las 5 columnas y avanzarla a `En Proceso` y luego a `Realizado`. Mostrar en **Gestiones -> Derivadas al Tubo** que el estado cambió automáticamente. | *"Así hacemos el seguimiento: el funcionario mueve su propia tarjeta en el Tubo Kanban a medida que avanza el caso en terreno, y el Libro de Gestiones se actualiza al instante con las mismas 5 etapas, sin llevar listas duplicadas."* |
| **`2:00 - 2:50`** | **Delegado / Supervisor** (`Rodrigo Morales Araya`) | Cambiar a la ventana del Supervisor `Rodrigo Morales`, abrir **Gestiones -> Evidencias**, revisar la foto subida por Matías Rojas y marcar dictamen **Aprobada**. | *"Ahora interviene la jefatura territorial: don Rodrigo Morales revisa la evidencia fotográfica en su bandeja. Ninguna gestión suma puntaje por sí sola; recién al aprobarse aquí queda validada."* |
| **`2:50 - 3:30`** | **Jefatura y Funcionario** (Consulta del resultado) | Abrir **Dashboard / Metas SGR (Semáforo)** en la ventana del Supervisor y volver un segundo a **Mis Metas** en la ventana de `Matías Rojas`. | *"¿Dónde se consulta el resultado? El supervisor ve de inmediato el impacto en el Semáforo de su delegación para tomar decisiones, y el propio funcionario ve actualizado su avance trimestral en Mis Metas."* |

[[PAGEBREAK]]

# 3. CIERRE Y DEFENSA ANTE PREGUNTAS (TODOS LOS INTEGRANTES)

## 3.1 Guion Breve de Cierre (45 Segundos — Participan los 3)
- **Benjamín Antipa (Qué tarea facilita):** *"En síntesis, el SGR facilita el trabajo diario de ventanilla y terreno porque elimina la doble digitación en planillas sueltas, autocompleta la ficha vecinal y une en un solo flujo la gestión, la evidencia y el tablero Kanban."*
- **Álvaro Obregón (Calidad y continuidad):** *"Todo esto opera sobre una base de datos verificada sin errores abiertos y respaldada por un Plan de Mantención Proactivo con copias diarias y tiempos de respuesta definidos."*
- **Emanuel Román Serón (Qué decisión ayuda a tomar):** *"Y para la Municipalidad, el sistema permite decidir con datos reales dónde reforzar equipos ante atrasos territoriales y evaluar metas trimestrales únicamente sobre trabajo comprobado. Muchas gracias, quedamos atentos a sus preguntas."*

## 3.2 Respuestas Claras para Preguntas de la Comisión y Clientes Municipales

1. **¿Qué está 100% operativo hoy en AWS y qué limitaciones siguen pendientes?**  
   *Respuesta:* Están 100% operativos el acceso por roles y delegación, recuperación de clave con PIN al correo, los 9 catálogos con exportación Excel, el registro unificado con autocompletado RUT y foto simultánea, el Tubo Kanban sincronizado en 5 estados, la Bandeja de Evidencias, el Semáforo, **Mis Metas**, la protección de datos sensibles (Ley N° 19.628) y la API REST documentada. Quedan pendientes dos tareas de infraestructura para paso a dominio municipal definitivo (**certificado HTTPS con dominio propio** y **2 GB de memoria SWAP**) y dos mejoras evolutivas (**adjuntos PDF multipágina**, ya que hoy valida fotografías, y **notificaciones automáticas por correo al mover tarjetas Kanban**).
2. **¿Cuál fue el hallazgo más importante que detectaron y corrigieron gracias a las pruebas?**  
   *Respuesta:* Detectamos tres mejoras clave que hoy están 100% resueltas: unificamos los **5 estados exactos 1-a-1** entre el Libro de Gestiones y el Tablero Kanban eliminando una lista redundante (`DEF-03`/`DEF-04`), unificamos en una sola transacción el guardado de gestión con evidencia fotográfica (`DEF-01`), y blindamos el ocultamiento de datos personales vecinales tanto en pantallas web como en la API REST (`DEF-05`).
3. **¿Cómo aseguran que un funcionario no vea ni modifique información que no le corresponde?**  
   *Respuesta:* Mediante control de acceso en servidor: cada cuenta está atada a su delegación territorial y a uno de los 3 niveles (`Administrador`, `Supervisor`, `Administrativo`). Un operador solo puede mover sus propias tarjetas Kanban, no puede aprobar sus propias evidencias ni entrar a mantenedores de usuarios, y recibe los datos sensibles de los vecinos ocultos conforme a la **Ley N° 19.628**.
4. **¿Cómo garantizan que el sistema siga funcionando bien después de la entrega (Plan de Mantención)?**  
   *Respuesta:* Definimos un Plan de Mantención bajo norma **ISO/IEC 14764** con 3 roles responsables, respaldos diarios automáticos de MySQL a las `02:00 AM`, simulacro mensual de restauración, acuerdos SLA de respuesta (`15 min` y solución `<= 2 h` ante incidentes críticos `P1`), pruebas automatizadas obligatorias antes de cada actualización y una hoja de ruta en 3 etapas hasta Amazon RDS y S3.
5. **¿Cómo se distribuyó el trabajo técnico entre los tres integrantes?**  
   *Respuesta:* **Emanuel Román Serón** lideró la arquitectura backend Django, seguridad RBAC/JWT, sincronización de estados, despliegue en AWS EC2 y consolidación documental; **Benjamín Antipa** lideró el diseño de interfaz con identidad municipal, adaptación móvil responsiva y flujos visuales; y **Álvaro Obregón** lideró el modelo relacional MySQL de 21 tablas, los conjuntos de datos municipales representativos y la ejecución/bitácora de pruebas de calidad.
