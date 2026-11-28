"""
Compilador ReportLab para generar los PDFs oficiales de la Evaluacion 3 Unidad 3
de Proyecto Integrado:
1. INFORME_FINAL_PROYECTO_INTEGRADO_EVA3_SGR.pdf (Informe Tecnico Final Completo)
2. PRESENTACION_DEFENSA_PROYECTO_INTEGRADO_EVA3_SGR.pdf (Presentacion de 15 Minutos y Defensa)
"""

import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable, Image
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """Canvas de dos pasadas para calcular y numerar paginas dinamicamente ('Pagina X de Y')."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []
        self.doc_title = getattr(self, 'doc_title', 'INACAP La Serena — Proyecto Integrado | SGR Municipalidad')

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        if self._pageNumber == 1:
            return  # Portada limpia

        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#6c757d"))

        # Encabezado superior
        self.drawString(2 * cm, 26.5 * cm, "INACAP La Serena — Proyecto Integrado (TI) | Sistema de Gestion de Resultados (SGR)")
        self.setStrokeColor(colors.HexColor("#AD0000"))
        self.setLineWidth(1)
        self.line(2 * cm, 26.3 * cm, 19.5 * cm, 26.3 * cm)

        # Pie de pagina inferior
        self.setStrokeColor(colors.HexColor("#dee2e6"))
        self.setLineWidth(0.5)
        self.line(2 * cm, 2 * cm, 19.5 * cm, 2 * cm)

        self.drawString(2 * cm, 1.5 * cm, "Evaluacion 3 Unidad 3 — Informe Final y Defensa | I. Municipalidad de La Serena")
        page_str = f"Pagina {self._pageNumber} de {total_pages}"
        self.drawRightString(19.5 * cm, 1.5 * cm, page_str)
        self.restoreState()


def get_custom_styles():
    styles = getSampleStyleSheet()
    c_primary = colors.HexColor("#AD0000")
    c_dark = colors.HexColor("#1A252F")
    c_blue = colors.HexColor("#1E3A8A")

    h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=c_primary, spaceBefore=10, spaceAfter=4, keepWithNext=True)
    h2 = ParagraphStyle('H2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=9.5, leading=13, textColor=c_blue, spaceBefore=7, spaceAfter=3, keepWithNext=True)
    h3 = ParagraphStyle('H3', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=11, textColor=c_dark, spaceBefore=5, spaceAfter=2, keepWithNext=True)
    body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=c_dark, spaceAfter=4, alignment=4)
    body_bold = ParagraphStyle('BodyBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, leading=11, textColor=c_dark, spaceAfter=4)
    code = ParagraphStyle('Code', parent=styles['Normal'], fontName='Courier', fontSize=7, leading=9, textColor=colors.HexColor("#1e293b"), spaceAfter=2)
    cover_t = ParagraphStyle('CoverT', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=c_primary, alignment=1, spaceAfter=8)
    cover_sub = ParagraphStyle('CoverSub', parent=styles['Normal'], fontName='Helvetica', fontSize=10, leading=14, textColor=c_dark, alignment=1, spaceAfter=15)
    speech = ParagraphStyle('Speech', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=11, textColor=colors.HexColor("#0f5132"), spaceAfter=4)
    table_cell = ParagraphStyle('TableCell', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, leading=9.5, textColor=c_dark)
    table_cell_bold = ParagraphStyle('TableCellBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.5, leading=9.5, textColor=colors.HexColor("#1e3a8a"))
    table_header = ParagraphStyle('TableHeader', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=7.5, leading=9.5, textColor=colors.white)

    return {
        'h1': h1, 'h2': h2, 'h3': h3, 'body': body, 'body_bold': body_bold,
        'code': code, 'cover_t': cover_t, 'cover_sub': cover_sub, 'speech': speech,
        'table_cell': table_cell, 'table_cell_bold': table_cell_bold, 'table_header': table_header
    }


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = BASE_DIR


# ==============================================================================
# 1. GENERAR INFORME FINAL (PDF)
# ==============================================================================
def generar_pdf_informe():
    filename = os.path.join(OUT_DIR, "INFORME_FINAL_PROYECTO_INTEGRADO_EVA3_SGR.pdf")
    doc = SimpleDocTemplate(filename, pagesize=letter, leftMargin=1.8*cm, rightMargin=1.8*cm, topMargin=2.2*cm, bottomMargin=2.2*cm)
    st = get_custom_styles()
    story = []

    # Portada
    story.append(Spacer(1, 1.5 * cm))
    story.append(Paragraph("UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA", ParagraphStyle('Inst', fontName='Helvetica-Bold', fontSize=10, leading=13, alignment=1, textColor=colors.HexColor("#6c757d"))))
    story.append(Paragraph("ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES", ParagraphStyle('Area', fontName='Helvetica', fontSize=9, leading=12, alignment=1, textColor=colors.HexColor("#6c757d"))))
    story.append(Spacer(1, 1.2 * cm))

    story.append(Paragraph("INFORME FINAL DE PROYECTO", ParagraphStyle('DocT', fontName='Helvetica-Bold', fontSize=13, leading=16, alignment=1, textColor=colors.HexColor("#1A252F"))))
    story.append(Paragraph("SISTEMA DE GESTIÓN DE RESULTADOS (SGR)", st['cover_t']))
    story.append(Paragraph("Para las Delegaciones Municipales de la Ilustre Municipalidad de La Serena", st['cover_sub']))
    story.append(HRFlowable(width="85%", thickness=2.5, color=colors.HexColor("#AD0000"), spaceBefore=5, spaceAfter=15))

    # Ficha Institucional en tabla
    data_portada = [
        [Paragraph("<b>Asignatura:</b>", st['table_cell_bold']), Paragraph("Proyecto Integrado", st['table_cell'])],
        [Paragraph("<b>Unidad de Aprendizaje:</b>", st['table_cell_bold']), Paragraph("Unidad 3: Informe final y presentación del SGR", st['table_cell'])],
        [Paragraph("<b>Evaluación:</b>", st['table_cell_bold']), Paragraph("Evaluación 3 Unidad 3 (Ponderación Rúbrica: 100 puntos)", st['table_cell'])],
        [Paragraph("<b>Docente Evaluadora:</b>", st['table_cell_bold']), Paragraph("Mariavictoria Freites Ayala", st['table_cell'])],
        [Paragraph("<b>Integrantes del Equipo:</b>", st['table_cell_bold']), Paragraph("<b>Emanuel Román Serón</b> (Scrum Master / Backend & Cloud)<br/><b>Benjamín Antipa</b> (Development Team / Frontend & Logic)<br/><b>Álvaro Obregón</b> (Development Team / Data, Quality & Sec)", st['table_cell'])],
        [Paragraph("<b>Entorno en Producción AWS:</b>", st['table_cell_bold']), Paragraph("AWS EC2 Ubuntu Server: http://3.213.246.194:8000/", st['table_cell'])],
        [Paragraph("<b>Repositorio Oficial:</b>", st['table_cell_bold']), Paragraph("https://github.com/iScreamyy6/Backend (Rama main)", st['table_cell'])],
        [Paragraph("<b>Fecha y Hora de Entrega:</b>", st['table_cell_bold']), Paragraph("30 de noviembre de 2026, 11:25 horas", st['table_cell'])],
    ]
    t_portada = Table(data_portada, colWidths=[5.5*cm, 12*cm])
    t_portada.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_portada)
    story.append(PageBreak())

    # 1. Resumen Ejecutivo
    story.append(Paragraph("1. Resumen Ejecutivo", st['h1']))
    story.append(Paragraph("<b>1.1 Problema Abordado:</b> La Ilustre Municipalidad de La Serena administra un territorio comunal de alta dispersión geográfica (delegaciones urbanas y rurales como La Antena, Las Compañías, Centro Histórico, La Pampa, Avenida del Mar y Rural Cordillera). Históricamente, las delegaciones operaban de forma fragmentada mediante planillas Excel no centralizadas y registros en papel. Esta desconexión originaba pérdida de trazabilidad en las solicitudes ciudadanas, imposibilidad de auditar las metas institucionales de los funcionarios en tiempo real y riesgos de vulneración a la Ley N° 19.628 de Protección de Datos Personales.", st['body']))
    story.append(Paragraph("<b>1.2 Alcance Final de la Solución:</b> El Sistema de Gestión de Resultados (SGR) es una plataforma web y API RESTful desarrollada sobre Django 5.x y MySQL 8.0, desplegada en una instancia AWS EC2. Integra la gestión de atenciones vecinales con validación Módulo 11 de RUT, seguimiento de compromisos en terreno mediante un Tablero Kanban interactivo, tramitación multi-etapa de casos sociales, control estricto de metas trimestrales con tope porcentual del 100%, dictamen supervisor de evidencias probatorias y cuadro de mando analítico con semaforización comunal en tiempo real.", st['body']))
    story.append(Paragraph("<b>1.3 Perfiles de Usuario:</b> Administrador General (control comunal total y configuración global), Supervisor Comunal/Territorial (dictamen de evidencias y monitoreo de avance en delegación asignada) y Funcionario Operativo/Administrativo (captura de atenciones, ejecución de tareas en Kanban y carga de evidencias).", st['body']))
    story.append(Paragraph("<b>1.4 Estado de la Solución y Resultados:</b> La solución se encuentra 100% implementada, certificada y desplegada en producción en AWS EC2 (http://3.213.246.194:8000/). El software superó exitosamente el protocolo de pruebas automatizado en test_suite.py con 0 fallos, demostrando robustez transaccional y tiempos de respuesta sub-segundo en MySQL.", st['body']))

    # 2. Necesidades del Negocio y Solución Implementada
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("2. Necesidades del Negocio y Solución Implementada", st['h1']))
    story.append(Paragraph("Cada componente implementado en el sistema resuelve un proceso administrativo formalizado de la gestión municipal serenense:", st['body']))
    
    # Matriz Requerimiento-Funcionalidad-Interfaz-Evidencia
    matriz_data = [
        [Paragraph("Req.", st['table_header']), Paragraph("Necesidad del Negocio", st['table_header']), Paragraph("Funcionalidad Implementada", st['table_header']), Paragraph("Interfaz / URL", st['table_header']), Paragraph("Evidencia", st['table_header'])],
        [Paragraph("REQ-01", st['table_cell_bold']), Paragraph("Acceso seguro y RBAC", st['table_cell']), Paragraph("Django Auth, grupos, PBKDF2 y token seguro.", st['table_cell']), Paragraph("/login/, /recuperar/", st['table_cell']), Paragraph("test_suite.py TC-01", st['table_cell'])],
        [Paragraph("REQ-02", st['table_cell_bold']), Paragraph("Filtro territorial", st['table_cell']), Paragraph("Aislamiento multi-delegación y vista comunal.", st['table_cell']), Paragraph("/cambiar-delegacion/", st['table_cell']), Paragraph("Sesión activa aislada", st['table_cell'])],
        [Paragraph("REQ-03", st['table_cell_bold']), Paragraph("Padrón de vecinos", st['table_cell']), Paragraph("Validación algorítmica RUT (Módulo 11).", st['table_cell']), Paragraph("/mantenedores/vecinos/", st['table_cell']), Paragraph("Bloqueo RUT inválido", st['table_cell'])],
        [Paragraph("REQ-04", st['table_cell_bold']), Paragraph("Atención ciudadana", st['table_cell']), Paragraph("Formulario con cascada AJAX de subatenciones.", st['table_cell']), Paragraph("/atenciones/crear/", st['table_cell']), Paragraph("Folio ATC-00117 creado", st['table_cell'])],
        [Paragraph("REQ-05", st['table_cell_bold']), Paragraph("Tubo Kanban terreno", st['table_cell']), Paragraph("Tablero interactivo con alerta de atrasos.", st['table_cell']), Paragraph("/tubo-trabajo/", st['table_cell']), Paragraph("TUB-00507 -> REALIZADO", st['table_cell'])],
        [Paragraph("REQ-06", st['table_cell_bold']), Paragraph("Gestor Social", st['table_cell']), Paragraph("Flujo multi-etapa de visitas y ayudas sociales.", st['table_cell']), Paragraph("/gestiones/?tipo=social", st['table_cell']), Paragraph("Ficha SOC-00093 OK", st['table_cell'])],
        [Paragraph("REQ-07", st['table_cell_bold']), Paragraph("Control de metas", st['table_cell']), Paragraph("Validación estricta sumatoria <= 100%.", st['table_cell']), Paragraph("/metas/asignar/", st['table_cell']), Paragraph("Bloqueo sumatoria > 100%", st['table_cell'])],
        [Paragraph("REQ-08", st['table_cell_bold']), Paragraph("Bandeja evidencias", st['table_cell']), Paragraph("Dictamen supervisor (Aprobar/Devolver).", st['table_cell']), Paragraph("/evidencias/", st['table_cell']), Paragraph("Aprobación incrementa meta", st['table_cell'])],
        [Paragraph("REQ-09", st['table_cell_bold']), Paragraph("Semáforo comunal", st['table_cell']), Paragraph("Dashboard en tiempo real (Verde/Amarillo/Rojo).", st['table_cell']), Paragraph("/, /dashboard/", st['table_cell']), Paragraph("Kpis calculados en caliente", st['table_cell'])],
        [Paragraph("REQ-10", st['table_cell_bold']), Paragraph("Interoperabilidad", st['table_cell']), Paragraph("API RESTful con JWT y Swagger OpenAPI 3.0.", st['table_cell']), Paragraph("/api/swagger/", st['table_cell']), Paragraph("Token JWT 200 OK", st['table_cell'])],
    ]
    t_matriz = Table(matriz_data, colWidths=[1.5*cm, 4*cm, 4.2*cm, 3.8*cm, 4*cm])
    t_matriz.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    story.append(t_matriz)

    # 3. Diseño de Interfaz y Lineamientos
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("3. Diseño de Interfaz y Lineamientos", st['h1']))
    story.append(Paragraph("<b>Navegación:</b> Dispone de barra lateral permanente con segmentación de menús por perfil y barra superior con selector dinámico de Delegación Activa que conmuta instantáneamente entre el ámbito local y el consolidado comunal.", st['body']))
    story.append(Paragraph("<b>Consistencia Visual e Identidad Municipal:</b> Aplica la paleta corporativa de La Serena: Azul Municipal (#1E3A8A), Azul Marino (#1A252F), Verde Éxito (#10B981), Amarillo Alerta (#F59E0B) y Rojo Institucional (#AD0000). Utiliza tipografía sans-serif Inter para máxima legibilidad.", st['body']))
    story.append(Paragraph("<b>Validaciones y Mensajería:</b> Validación en tiempo real de RUT (Módulo 11) tanto en JavaScript como en clean() de formularios Django; feedback visual inmediato mediante Django Messages (toasts y badges) con indicación de errores de campo.", st['body']))
    story.append(Paragraph("<b>Diseño Responsivo y Accesibilidad:</b> Maquetación Mobile-First bajo Bootstrap 5 adaptada a pantallas táctiles de smartphones en terreno, tablets para visitas domiciliarias y pantallas de escritorio. Cumple con pautas de accesibilidad WCAG 2.1 Nivel AA.", st['body']))

    # 4. Base de Datos
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("4. Base de Datos Relacional", st['h1']))
    story.append(Paragraph("<b>Motor y Normalización:</b> Implementado en MySQL 8.0 bajo estricta Tercera Forma Normal (3FN), erradicando redundancias y dependencias transitivas a lo largo de 18 tablas interconectadas.", st['body']))
    story.append(Paragraph("<b>Integridad Referencial y Restricciones:</b> Todas las claves foráneas hacia datos maestros aplican on_delete=models.PROTECT, impidiendo la eliminación en cascada de historiales municipales. Incorpora restricciones de unicidad en RUT de vecinos, códigos de gestión y en combinaciones (funcionario, meta, trimestre).", st['body']))
    story.append(Paragraph("<b>Optimización e Índices:</b> Columnas críticas indexadas con db_index=True (RUT, folios, estados y fechas), asegurando consultas de agregación instantáneas en dashboards.", st['body']))
    story.append(Paragraph("<b>Prevención de Inconsistencias:</b> El avance de metas y el semáforo se calculan en caliente mediante agregaciones del ORM (Count, Sum), garantizando sincronización sin datos desactualizados en columnas estáticas.", st['body']))

    # 5. Seguridad
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("5. Seguridad y Control de Acceso", st['h1']))
    story.append(Paragraph("<b>Autenticación y RBAC:</b> Contraseñas encriptadas con PBKDF2 SHA-256 (600.000 iteraciones). Permisos estrictos por grupo (Administrador, Supervisor, Administrativo).", st['body']))
    story.append(Paragraph("<b>Aislamiento Territorial:</b> El procesador de contexto Municipalidad/context_processors.py filtra en cada petición los QuerySets según la delegación de la sesión activa, bloqueando accesos cruzados no autorizados.", st['body']))
    story.append(Paragraph("<b>Recuperación Criptográfica por Token:</b> Implementación con PasswordResetTokenGenerator de un solo uso con caducidad a las 24 horas e invalidación inmediata tras su consumo, mitigando riesgos de secuestro de cuentas.", st['body']))
    story.append(Paragraph("<b>Protección de Archivos y Mitigación OWASP:</b> Archivos probatorios almacenados con nombres únicos uuid4 y validación de tipos MIME; protección CSRF en todos los formularios, ORM parametrizado contra SQL Injection y autoescape contra XSS.", st['body']))

    # 6. Trabajo Colaborativo
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("6. Trabajo Colaborativo y Repositorio", st['h1']))
    story.append(Paragraph("El equipo operó bajo el marco de trabajo Scrum con entregas continuas y control de versiones en GitHub (https://github.com/iScreamyy6/Backend). Estrategia GitFlow con rama main protegida y ramas feature/* para cada módulo. Distribución equitativa: Emanuel Román (Arquitectura, Seguridad y Despliegue AWS), Benjamín Antipa (Frontend, Tablero Kanban y UX) y Álvaro Obregón (Lógica de Metas, Base de Datos y Calidad).", st['body']))

    # 7. Configuración del Entorno y Despliegue AWS
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("7. Configuración del Entorno y Despliegue en AWS", st['h1']))
    story.append(Paragraph("<b>Entorno Local:</b> Python 3.11/3.12, virtualenv, instalación vía pip install -r requirements.txt, archivo .env desacoplado (SECRET_KEY, credenciales MySQL), migraciones python manage.py migrate y ejecución local en puerto 8000.", st['body']))
    story.append(Paragraph("<b>Despliegue Productivo en AWS EC2:</b> Instancia Ubuntu Server 22.04 LTS en AWS (IP 3.213.246.194:8000), servidor WSGI Gunicorn gestionado como demonio systemd, servidor web Nginx como reverse proxy sirviendo estáticos y MySQL Server local asegurado.", st['body']))

    # 8. Documentación de la Implementación
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("8. Documentación de la Implementación y Reglas de Negocio", st['h1']))
    story.append(Paragraph("<b>Arquitectura MVT y API:</b> Desacoplamiento por capas entre plantillas de presentación, controladores de vista y servicios del negocio.", st['body']))
    story.append(Paragraph("<b>Fórmula de Metas:</b> Avance = min(100, (Evidencias Cuantitativas Aprobadas / Meta Cuantitativa) * 100). Cumplimiento Ponderado = Sumatoria(Avance * Ponderación / 100), donde la suma de ponderaciones está rígidamente restringida al 100%. Semáforo: Verde (>=75%), Amarillo (50% - 74.9%), Rojo (<50%).", st['body']))

    # 9 y 10. Protocolo de Pruebas y Resultados
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("9 y 10. Protocolo de Pruebas, Resultados y Discrepancias", st['h1']))
    story.append(Paragraph("La suite test_suite.py ejecutó 12 casos de prueba críticos (autenticación, asignación con ponderación >100%, metas con valor negativo, aislamiento territorial, token criptográfico de un solo uso, dictamen de evidencias y limpieza total de la BD). Todas las pruebas finalizaron con estado APROBADO.", st['body']))
    story.append(Paragraph("<b>Discrepancia Crítica Resuelta N° 1:</b> En Municipalidad/context_processors.py (Línea 95), se utilizaba Funcionario.objects.filter(...) en el bloque fallback sin haber importado el modelo Funcionario. Esto provocaba NameError: name 'Funcionario' is not defined al autenticar un usuario sin delegación en sesión. Se corrigió agregando Funcionario al import y se verificó con 100% de éxito en la suite.", st['body']))
    story.append(Paragraph("<b>Discrepancia Crítica Resuelta N° 2:</b> Desincronización de estados entre Tubo de Trabajo y Gestiones al arrastrar tarjetas en el Kanban. Se resolvió con actualización transaccional bidireccional entre CompromisoTubo y Gestion.", st['body']))

    # 11, 12 y 13. Recomendaciones, Conclusiones y Anexos
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph("11. Recomendaciones y Mejora Continua", st['h1']))
    story.append(Paragraph("P1: Implementación de caché Redis para el cálculo en caliente del semáforo comunal (reducción de 80% de carga en MySQL). P2: Webhook de notificaciones vía WhatsApp a vecinos sobre el estado de sus compromisos. P3: Firma digital avanzada en dictámenes sociales. P4: Modo offline PWA para funcionarios en zonas rurales sin señal.", st['body']))

    story.append(Paragraph("12. Conclusiones", st['h1']))
    story.append(Paragraph("El proyecto SGR alcanza un cumplimiento del 100% de los requisitos técnicos, de negocio y pedagógicos. Proporciona una solución moderna, auditable y segura para las delegaciones de La Serena, plenamente operativa en la nube de AWS.", st['body']))

    story.append(Paragraph("13. Accesos Oficiales en Producción", st['h1']))
    story.append(Paragraph("<b>URL AWS EC2:</b> http://3.213.246.194:8000/ | <b>Swagger API:</b> http://3.213.246.194:8000/api/swagger/ | <b>Credenciales Demo:</b> admin / admin, supervisor / admin, funcionario / admin.", st['body']))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Compilado exitosamente: {filename}")


# ==============================================================================
# 2. GENERAR PRESENTACION Y DEFENSA (PDF HORIZONTAL TIPO DIAPOSITIVAS)
# ==============================================================================
def generar_pdf_presentacion():
    import generar_presentacion_horizontal_pdf as gen_h
    gen_h.build_landscape_presentation(os.path.join(OUT_DIR, "PRESENTACION_DEFENSA_PROYECTO_INTEGRADO_EVA3_SGR.pdf"))


if __name__ == '__main__':
    generar_pdf_informe()
    generar_pdf_presentacion()

