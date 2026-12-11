# 1. ESTRATEGIA DE EXPOSICIÓN ORAL PARA CLIENTES (12–15 MINUTOS)

## 1.1 Principios Clave para Hablarle al Cliente Municipal
Esta presentación está diseñada para que **directivos municipales, delegados territoriales y la comisión evaluadora** comprendan el valor real del sistema sin abrumarse con tecnicismos de programación:
- **Traducir código a beneficios concretos:** en lugar de hablar de "serializadores o consultas ORM", explicar *"cada perfil solo ve lo que necesita y los datos privados del vecino quedan protegidos por ley"*.
- **Hilo conductor claro (Diagnóstico -> Plan de Mejora -> Diseño -> Resultados -> Mantención):** demostrar que cada pantalla responde a un problema real de las 4 delegaciones (`[D01]` Las Compañías, `[D02]` La Antena, `[D03]` Centro, `[D04]` Rural).
- **Respaldo cuantificable:** apoyar las afirmaciones con las cifras reales medidas en el cierre (`9/12` requerimientos completos, `2` parciales, `1` pendiente de infraestructura, `21` tablas integradas, `6/6` pruebas Selenium aprobadas y `0` fallos críticos abiertos).

## 1.2 Distribución Recomendada del Equipo (3 Integrantes)

| Bloque / Diapositivas | Expositor Recomendado | Duración | Ideas Centrales a Comunicar |
| :--- | :--- | :---: | :--- |
| **Slides 1 a 3** (Portada, Diagnóstico y Plan de Mejora) | **Emanuel Román Serón** | `3 min` | Presentar el desafío municipal de las 4 delegaciones, los 4 dolores detectados y cómo el SGR transforma planillas dispersas en trazabilidad real. |
| **Slides 4 a 8** (Flujo 5 Pasos, Roles/Privacidad, Kanban, Semáforo y Uso Móvil) | **Benjamín Antipa** | `4 min` | Explicar con las capturas reales lo simple que es registrar una gestión con foto, usar el tablero de 5 columnas, aprobar evidencias y consultar desde el celular. |
| **Demo en Vivo** (Slide 12 en paralelo en el navegador) | **Emanuel + Benjamín** | `4 min` | Ejecutar el recorrido guiado de 5 pasos en vivo sin errores (ver Sección 2). |
| **Slides 9 a 11 y 13** (Resultados, Normativas y Plan de Mantención) | **Álvaro Obregón** | `3 min` | Mostrar los gráficos cuantificables (`0` fallos abiertos), cumplimiento de Ley N° 19.628 / ISO 27001 y el Plan de Mantención Proactivo con SLA y escalabilidad. |

[[PAGEBREAK]]

# 2. GUION DE DEMOSTRACIÓN EN VIVO FLUIDA (CRITERIO 4.1.2.2)

## 2.1 Checklist Obligatorio 15 Minutos Antes de Entrar
1. **Encender la instancia AWS EC2** desde la consola AWS Academy y verificar que `http://3.213.246.194/login/` responda con código `200` (dejar como respaldo local un servidor Django preparado solo en caso de caída de red del aula).
2. **Tener dos pestañas preparadas** en Chrome antes de proyectar:
   - *Pestaña 1:* Sesión Administrador (para mostrar selector multi-delegación, Kanban, Bandeja de Evidencias y Semáforo).
   - *Pestaña 2 (o ventana incógnito):* Sesión Operador / Administrativo (para demostrar al instante el acceso mínimo y el ocultamiento de datos vecinales + **Mis Metas**).
3. **Verificar pantalla limpia:** zoom al `100%`, barra de marcadores oculta y una gestión de ejemplo lista para transicionar sin escribir textos largos improvisados.

## 2.2 Secuencia Guiada de 5 Minutos

| Paso | Acción Exacta en Pantalla | Qué Decir en Voz Alta al Cliente |
| :---: | :--- | :--- |
| **1** | Mostrar `/login/` -> ingresar como Administrador -> alternar selector superior entre `[D01] Las Compañías` y `Todas`. Luego mostrar brevemente ventana con usuario Administrativo (`Mis Metas` y listado protegido). | *"El sistema identifica automáticamente la oficina de cada funcionario. Como jefatura puedo ver toda la comuna, mientras que un funcionario operativo ve únicamente sus gestiones, su avance propio en Mis Metas y no expone teléfonos ni direcciones privadas de los vecinos."* |
| **2** | Ir a `+ Nueva Gestión`, digitar RUT de vecino existente (autocompletado automático), activar derivación al Tubo, adjuntar imagen de prueba y guardar. | *"Si el vecino ya vino antes a otra delegación, sus datos se completan solos. Y en el mismo formulario el funcionario puede derivar al tablero y subir la foto de respaldo sin dar pasos extra."* |
| **3** | Abrir `Tubo de Trabajo` (`/agenda/resumen/`), mostrar las 5 columnas exactas y cambiar de estado una tarjeta (`En Proceso` -> `Realizado`), luego abrir `Gestiones -> Derivadas al Tubo`. | *"Todo el equipo ve las mismas 5 etapas. Cuando terreno marca una gestión como Realizada en el tablero, el Libro General de Gestiones se actualiza al instante sin duplicar planillas."* |
| **4** | Abrir `Gestiones -> Evidencias`, mostrar una evidencia pendiente y explicar la diferencia entre `Aprobar`, `Requiere Información` y `Rechazar`, luego abrir `Metas SGR -> Semáforo`. | *"Aquí evitamos que las metas se inflen solas: únicamente una evidencia aprobada por el supervisor suma avance en el Semáforo Comunal."* |
| **5** | Descargar un Excel desde `Mantenedores CRUD` y mostrar vista móvil (`F12 -> 390×844` o captura móvil). | *"Cada catálogo se exporta a Excel con un clic para cuentas públicas y el tablero funciona sin problemas desde el celular del inspector en terreno."* |

[[PAGEBREAK]]

# 3. BANCO DE PREGUNTAS CRÍTICAS DE DEFENSA (CRITERIO 4.1.3.8)

## 3.1 Preguntas de Clientes / Directivos Municipales (En Lenguaje Claro)

1. **¿Qué tan difícil es para un funcionario con poca experiencia aprender a usar el sistema?**  
   *Respuesta:* El sistema replica la estructura municipal real (Atenciones, Gestiones, Tablero Visual y Mis Metas) con botones claros, alertas comprensibles ante errores y autocompletado por RUT. Además entregamos un Manual de Usuario ilustrado paso a paso por cada perfil.
2. **¿Cómo evitan que un funcionario sume avances a sus metas sin haber realizado el trabajo?**  
   *Respuesta:* Subir una foto no suma avance por sí solo. Toda evidencia queda *"En Revisión"* hasta que un Supervisor o Delegado la evalúa en la Bandeja de Evidencias y la marca como *"Aprobada"*; si falta respaldo, exige ingresar una observación obligatoria. Además, el sistema bloquea superar el `100%` de ponderación.
3. **¿Un funcionario de Las Compañías puede ver o editar casos de la delegación Rural?**  
   *Respuesta:* No. El sistema filtra automáticamente la información en el servidor según la delegación asignada al usuario; solo el Administrador General tiene visibilidad comunal transversal.
4. **¿Qué pasa si se cae la luz o falla el servidor donde está alojado el sistema?**  
   *Respuesta:* El sistema corre en la nube AWS con reinicio automático del servicio ante fallas y respaldo diario automático de la base de datos a las `02:00 AM`, con un tiempo de respuesta ante incidentes críticos de máximo `15 minutos` y recuperación objetivo en hasta `2 horas`.
5. **¿Qué nos falta implementar para pasar a operación masiva con dominio oficial del municipio?**  
   *Respuesta:* Solo dos tareas de infraestructura planificadas en el Plan de Mantención (Etapa 1): asignar el dominio `.laserena.cl` con certificado HTTPS y configurar `2 GB` de memoria SWAP; más dos mejoras evolutivas documentadas (adjuntos PDF multipágina y avisos por correo Kanban).

## 3.2 Preguntas Técnicas de la Comisión Evaluadora (Con Respaldo de Ingeniería)

6. **¿Cómo garantizan realmente la privacidad de datos sensibles (Ley N° 19.628) más allá de ocultar columnas HTML?**  
   *Respuesta:* La protección se aplica en el servidor: en las vistas web se condicionan los campos entregados según el grupo RBAC (`Administrador`, `Supervisor`, `Administrativo`), y en la capa API RESTful (`api/serializers.py`) existen serializadores diferenciados que omiten `rut`, `telefono`, `correo` y `direccion` en la salida JSON del operador y los preservan intactos en BD durante ediciones parciales `PUT`/`PATCH`.
7. **¿Por qué eliminaron la vista lista de compromisos y sincronizaron 5 estados entre Gestiones y Kanban?**  
   *Respuesta:* Durante las pruebas de regresión detectamos redundancia y desfase entre los 3 estados originales de `Actividad` y las 5 columnas de `Compromiso`. Mediante migraciones (`actividades.0011` y `agenda.0005`) unificamos 5 estados 1-a-1, implementamos actualización bidireccional y redirigimos `/agenda/` hacia `/agenda/resumen/`, manteniendo la vista de tabla exclusivamente en `/actividades/?filtro=tubo`.
8. **¿Cómo previenen vulnerabilidades tipo BOLA/IDOR o acceso no autorizado?**  
   *Respuesta:* Todas las rutas web exigen sesión (`@login_required`) y validan membresía RBAC + filtro `delegacion_context()`. En la API REST (`/api/v1/`), cada petición requiere token `JWT Bearer`, el handler `obtener_delegaciones_autorizadas_api()` bloquea consultas o mutaciones a delegaciones ajenas con `403 Forbidden`, y `custom_exception_handler()` impide filtrar trazas SQL devolviendo códigos JSON controlados (`400`, `401`, `403`, `404`, `409`).
9. **¿Qué decisiones tomaron para evitar pérdida de integridad en MySQL (`21` tablas en 3NF)?**  
   *Respuesta:* Normalizamos a 3NF separando catálogos maestros (`organizacion`), padrón ciudadano (`Vecino`) y tablas transaccionales (`actividades`, `agenda`, `resultados`). Las llaves foráneas maestras usan `on_delete=RESTRICT/PROTECT` (evitando borrados en cascada accidentales), los campos de estado usan enumeraciones consistentes y las consultas de listados emplean `select_related()`/`prefetch_related()` para evitar consultas N+1.
10. **¿Cómo probaron la versión final y qué dejaron sin ejecutar deliberadamente?**  
    *Respuesta:* Ejecutamos `manage.py check` (`0` errores), `spectacular --validate` (`exit code 0`), `test_api.py` (`6/6 OK`), `test_suite.py` (`21/21` tablas limpias al finalizar) y `test_selenium.py` (`6/6` flujos en Chrome real en `48.83s`, `0` residuos). Por transparencia metodológica, documentamos que el test de carga `ab` en vivo sobre la micro-instancia actual (`951 MiB` sin SWAP) no se re-ejecutó sobre AWS para resguardar su estabilidad antes de la defensa.
11. **¿Qué incluye exactamente la Propuesta del Plan de Mantención (`4.1.4.4`)?**  
    *Respuesta:* Se rige por **ISO/IEC 14764** cubriendo mantenimiento preventivo (diario, semanal, mensual), correctivo (SLA `P1`..`P4`), perfectivo (trimestral) y adaptativo (anual), definiendo 3 roles responsables, herramientas concretas (`cron`, `mysqldump`, `systemd`, `Nginx`, `GitHub`, suites automatizadas) y escalabilidad en 3 etapas hasta RDS y S3.
12. **¿Cuál fue la contribución verificable de cada integrante en el repositorio?**  
    *Respuesta:* **Emanuel Román Serón** lideró arquitectura Django, seguridad RBAC/JWT, recuperación SMTP, fixes finales, AWS EC2 y documentación (`6cfafb9`, `620d3db`, `833273e`, `f44901b`, `14efec4`); **Benjamín Antipa** lideró diseño UI municipal, plantillas responsivas y wireframes (`c6f3e62`, `f11e79f`, `c4f4ae4`); y **Álvaro Obregón** lideró el MER de MySQL (`20+` tablas), scripts de datos y baterías de prueba QA (`210fb22`, `c8b0c4e`, `48291b0`).
