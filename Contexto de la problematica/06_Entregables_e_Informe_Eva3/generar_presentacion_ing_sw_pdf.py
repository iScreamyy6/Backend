"""
Compilador ReportLab para generar la Presentacion Oficial de Defensa en Diapositivas Horizontales
(Letter Landscape 16:9) para la Evaluacion Sumativa N° 3 de Ingenieria de Software (TI2043):
Archivo de salida:
  Contexto de la problematica/06_Entregables_e_Informe_Eva3/PRESENTACION_DEFENSA_EVA3_ING_SW.pdf
"""

import os
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as PlatypusImage
)
from reportlab.pdfgen import canvas


class IngSwSlideCanvas(canvas.Canvas):
    """Canvas horizontal con encabezados y pies institucionales para Defensa Ing. de Software Eva 3."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_slide_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_slide_decorations(self, total_pages):
        self.saveState()
        w, h = 27.94 * cm, 21.59 * cm

        if self._pageNumber == 1:
            self.setFillColor(colors.HexColor("#AD0000"))
            self.rect(0, h - 0.85 * cm, w, 0.85 * cm, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#1E3A8A"))
            self.rect(0, h - 1.05 * cm, w, 0.2 * cm, fill=1, stroke=0)

            self.setFillColor(colors.HexColor("#1A252F"))
            self.rect(0, 0, w, 0.85 * cm, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#AD0000"))
            self.rect(0, 0.85 * cm, w, 0.15 * cm, fill=1, stroke=0)
            self.restoreState()
            return

        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#AD0000"))
        self.drawString(1.4 * cm, 20.6 * cm, "SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — ILUSTRE MUNICIPALIDAD DE LA SERENA")

        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawRightString(26.5 * cm, 20.6 * cm, "INGENIERÍA DE SOFTWARE (TI2043) | EVALUACIÓN SUMATIVA N° 3 (35%)")

        self.setStrokeColor(colors.HexColor("#AD0000"))
        self.setLineWidth(1.5)
        self.line(1.4 * cm, 20.4 * cm, 26.5 * cm, 20.4 * cm)

        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(1.4 * cm, 1.25 * cm, 26.5 * cm, 1.25 * cm)

        self.setFont("Helvetica", 7)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawString(
            1.4 * cm, 0.85 * cm,
            "INACAP Sede La Serena | Repositorio: github.com/iScreamyy6/Backend | Nueva Instancia AWS EC2: http://3.213.246.194/"
        )

        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#1E3A8A"))
        self.drawRightString(26.5 * cm, 0.85 * cm, f"Diapositiva {self._pageNumber} de {total_pages}")

        self.restoreState()


def get_slide_styles():
    c_primary = colors.HexColor("#AD0000")
    c_dark = colors.HexColor("#1A252F")
    c_blue = colors.HexColor("#1E3A8A")
    c_gray = colors.HexColor("#475569")

    return {
        'title_slide': ParagraphStyle('TitleSlide', fontName='Helvetica-Bold', fontSize=12.5, leading=15, textColor=c_blue, spaceAfter=3),
        'cat_slide': ParagraphStyle('CatSlide', fontName='Helvetica-Bold', fontSize=7.5, leading=9.5, textColor=c_primary, spaceAfter=2),
        'body_slide': ParagraphStyle('BodySlide', fontName='Helvetica', fontSize=7.8, leading=10.5, textColor=c_dark, spaceAfter=3),
        'bullet_slide': ParagraphStyle('BulletSlide', fontName='Helvetica', fontSize=7.4, leading=10, textColor=c_dark, leftIndent=6, spaceAfter=2.5),
        'code_slide': ParagraphStyle('CodeSlide', fontName='Courier', fontSize=6.7, leading=8.8, textColor=colors.HexColor("#0f172a"), spaceAfter=2),
        'card_title': ParagraphStyle('CardTitle', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=c_blue, spaceAfter=3),
        'table_cell': ParagraphStyle('TableCell', fontName='Helvetica', fontSize=7, leading=9.2, textColor=c_dark),
        'table_cell_bold': ParagraphStyle('TableCellBold', fontName='Helvetica-Bold', fontSize=7, leading=9.2, textColor=c_blue),
        'table_hdr': ParagraphStyle('TableHdr', fontName='Helvetica-Bold', fontSize=7.2, leading=9.5, textColor=colors.white),
        'cover_inst': ParagraphStyle('CoverInst', fontName='Helvetica-Bold', fontSize=9.5, leading=12.5, alignment=1, textColor=c_gray),
        'cover_t': ParagraphStyle('CoverT', fontName='Helvetica-Bold', fontSize=18, leading=22, alignment=1, textColor=c_blue, spaceAfter=4),
        'cover_sub': ParagraphStyle('CoverSub', fontName='Helvetica-Bold', fontSize=10, leading=13, alignment=1, textColor=c_primary, spaceAfter=8),
        'cover_desc': ParagraphStyle('CoverDesc', fontName='Helvetica', fontSize=8.5, leading=11.5, alignment=1, textColor=c_dark, spaceAfter=10),
    }


def make_flowable_image(path, max_w=12.4 * cm, max_h=12.0 * cm):
    """Escala una imagen manteniendo exactamente su proporcion."""
    if not os.path.exists(path):
        return Paragraph(f"<i>[Imagen no encontrada: {os.path.basename(path)}]</i>", getSampleStyleSheet()['Normal'])
    try:
        im = PILImage.open(path)
        w_orig, h_orig = im.size
        ratio = min(max_w / w_orig, max_h / h_orig)
        return PlatypusImage(path, width=w_orig * ratio, height=h_orig * ratio)
    except Exception as e:
        return Paragraph(f"<i>[Error cargando imagen: {e}]</i>", getSampleStyleSheet()['Normal'])


def card_box(paragraphs, st, bg_color="#F8FAFC", border_color="#CBD5E1", width=11.8 * cm):
    t = Table([[paragraphs]], colWidths=[width])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor(bg_color)),
        ('BOX', (0, 0), (-1, -1), 0.8, colors.HexColor(border_color)),
        ('TOPPADDING', (0, 0), (-1, -1), 7),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ('LEFTPADDING', (0, 0), (-1, -1), 9),
        ('RIGHTPADDING', (0, 0), (-1, -1), 9),
    ]))
    return t


def slide_header(story, st, cat_text, title_text):
    story.append(Paragraph(cat_text, st['cat_slide']))
    story.append(Paragraph(title_text, st['title_slide']))
    story.append(Spacer(1, 0.25 * cm))


def two_col_slide(story, left_flowables, right_flowables, left_w=11.8 * cm, right_w=13.0 * cm):
    t = Table([[left_flowables, right_flowables]], colWidths=[left_w, right_w])
    t.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(t)


def build_ing_sw_presentation(output_pdf_path=None):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    if output_pdf_path is None:
        output_pdf_path = os.path.join(base_dir, "PRESENTACION_DEFENSA_EVA3_ING_SW.pdf")

    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=landscape(letter),
        leftMargin=1.3 * cm,
        rightMargin=1.3 * cm,
        topMargin=1.25 * cm,
        bottomMargin=1.1 * cm,
    )

    st = get_slide_styles()
    story = []

    ctx_dir = os.path.dirname(base_dir)
    img_dir = os.path.join(ctx_dir, "02_Modelamiento_y_Diseno", "Pantallazos_Sistema_Real")
    diag_dir = os.path.join(ctx_dir, "02_Modelamiento_y_Diseno", "Diagramas")

    # =========================================================================
    # DIAPOSITIVA 1: PORTADA INSTITUCIONAL
    # =========================================================================
    story.append(Spacer(1, 1.8 * cm))
    story.append(Paragraph("UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA", st['cover_inst']))
    story.append(Paragraph("ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES · TI2043 INGENIERÍA DE SOFTWARE", st['cover_inst']))
    story.append(Spacer(1, 0.7 * cm))
    story.append(Paragraph("SISTEMA DE GESTIÓN DE RESULTADOS (SGR)", st['cover_t']))
    story.append(Paragraph("ILUSTRE MUNICIPALIDAD DE LA SERENA — EVALUACIÓN SUMATIVA N° 3 (35%)", st['cover_sub']))
    story.append(Paragraph(
        "Defensa de Prototipo Funcional, Wireframes Interactivos, Metodología Scrum/Cascada,<br/>"
        "Calidad ISO/IEC 25010, Ciberseguridad OWASP y Despliegue Cloud en Nueva Instancia AWS EC2",
        st['cover_desc']
    ))
    story.append(Spacer(1, 0.4 * cm))

    t_cover = Table([
        [Paragraph("<b>PARÁMETRO INSTITUCIONAL</b>", st['table_hdr']), Paragraph("<b>ESPECIFICACIÓN OFICIAL DEL PROYECTO</b>", st['table_hdr'])],
        [Paragraph("<b>Asignatura / Docente</b>", st['table_cell_bold']), Paragraph("Ingeniería de Software (TI2043) — Docente: Mariavictoria Freites Ayala", st['table_cell'])],
        [Paragraph("<b>Equipo de Desarrollo</b>", st['table_cell_bold']), Paragraph("Emanuel Román Serón (Scrum Master) · Benjamín Antipa · Álvaro Obregón", st['table_cell'])],
        [Paragraph("<b>Nueva Instancia AWS EC2</b>", st['table_cell_bold']), Paragraph("http://3.213.246.194/ (Ubuntu 26.04.1 LTS + Nginx Puerto 80 + Django 6.1.1 + MySQL 8.4.13)", st['table_cell'])],
        [Paragraph("<b>Wireframes y phpMyAdmin</b>", st['table_cell_bold']), Paragraph("http://3.213.246.194/wireframes/ | http://3.213.246.194/phpmyadmin/", st['table_cell'])],
        [Paragraph("<b>Repositorio y Fecha</b>", st['table_cell_bold']), Paragraph("https://github.com/iScreamyy6/Backend · Defensa: Diciembre de 2026 (Máx. 10 min)", st['table_cell'])],
    ], colWidths=[6.5 * cm, 17.5 * cm])
    t_cover.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#AD0000")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_cover)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 2: DIAGNÓSTICO Y TENDENCIAS CLOUD (CRITERIO 3.1.1)
    # =========================================================================
    slide_header(story, st, "CRITERIO 3.1.1 · CLOUD COMPUTING, IaaS Y SaaS", "2. Problemática Municipal y Despliegue en Nueva Instancia AWS EC2")
    left_2 = [
        card_box([
            Paragraph("Brechas Operacionales Detectadas", st['card_title']),
            Paragraph("• <b>Desconexión territorial:</b> Las 4 delegaciones ([D01] Las Compañías, [D02] La Antena, [D03] Centro y [D04] Rural) operaban con planillas Excel aisladas.", st['bullet_slide']),
            Paragraph("• <b>Pérdida de trazabilidad:</b> Compromisos sin código correlativo ni seguimiento unificado de plazos vencidos.", st['bullet_slide']),
            Paragraph("• <b>Brecha probatoria y de metas:</b> Falta de evidencias fotográficas validadas antes de ponderar metas de desempeño.", st['bullet_slide']),
        ], st, bg_color="#FFF5F5", border_color="#FECACA"),
        Spacer(1, 0.35 * cm),
        card_box([
            Paragraph("Arquitectura Cloud Real: IaaS + SaaS", st['card_title']),
            Paragraph("• <b>Modelo IaaS (AWS EC2 3.213.246.194):</b> Servidor Ubuntu 26.04.1 LTS con Nginx en puerto 80 hacia <code>sgr-django.service</code> (Django 6.1.1 / Python 3.14.4) y MySQL 8.4.13.", st['bullet_slide']),
            Paragraph("• <b>Proyección SaaS Multi-Delegación:</b> Operación 100% web desde cualquier territorio sin instalación local, aislando datos mediante sesión territorial y RBAC.", st['bullet_slide']),
        ], st, bg_color="#EFF6FF", border_color="#BFDBFE"),
    ]
    right_2 = [
        make_flowable_image(os.path.join(img_dir, "01_login.png"), max_w=12.5 * cm, max_h=12.0 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Portal oficial en producción: http://3.213.246.194/login/ (Acceso dual y recuperación SMTP TLS)</i>", st['body_slide']),
    ]
    two_col_slide(story, left_2, right_2)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 3: JUSTIFICACIÓN DE ELECCIONES DE ETAPA 2 (ACTIVIDAD 2 & RÚBRICA 2)
    # =========================================================================
    slide_header(story, st, "ACTIVIDAD 2 & RÚBRICA 2 (20 PTS) · METODOLOGÍA HÍBRIDA", "3. Justificación de Elecciones de la Evaluación 2: Cascada + Scrum y Stack")
    t_met = Table([
        [Paragraph("<b>ELECCIÓN DE ETAPA 2</b>", st['table_hdr']), Paragraph("<b>JUSTIFICACIÓN DE INGENIERÍA</b>", st['table_hdr']), Paragraph("<b>IMPACTO VERIFICABLE EN EL PROTOTIPO</b>", st['table_hdr'])],
        [Paragraph("<b>Cascada en Análisis<br/>(Eva 1 y Eva 2)</b>", st['table_cell_bold']), Paragraph("El dominio municipal exige congelar reglas legales, 38 requerimientos y normalización en 3NF antes de codificar.", st['table_cell']), Paragraph("Modelo Entidad-Relación sólido en MySQL 8.4.13 con llaves foráneas y cero registros huérfanos.", st['table_cell'])],
        [Paragraph("<b>Scrum en Construcción<br/>(3 Sprints de 2 sem)</b>", st['table_cell_bold']), Paragraph("Iteraciones cortas con Sprint Planning, Daily, Sprint Review y Retrospectiva junto al Product Owner.", st['table_cell']), Paragraph("Entrega incremental validada: Sprint 1 Auth/RBAC, Sprint 2 CRUDs/Gestiones, Sprint 3 Kanban/Calidad.", st['table_cell'])],
        [Paragraph("<b>Django 6.1.1 + MVT<br/>+ Python 3.14.4</b>", st['table_cell_bold']), Paragraph("Filosofía Batteries-Included: ORM parametrizado (anti SQLi), CSRF nativo, Auth/Groups y Templates.", st['table_cell']), Paragraph("Separación limpia Modelos / Vistas / Plantillas con respuesta rápida y alta mantenibilidad.", st['table_cell'])],
        [Paragraph("<b>MySQL 8.4.13 InnoDB<br/>+ phpMyAdmin</b>", st['table_cell_bold']), Paragraph("Motor transaccional ACID para folios correlativos (GES/SOC/TUB/EVI) y control relacional estricto.", st['table_cell']), Paragraph("Auditoría física directa vía http://3.213.246.194/phpmyadmin/ y migraciones ORM limpias.", st['table_cell'])],
    ], colWidths=[5.2 * cm, 10.0 * cm, 9.8 * cm])
    t_met.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(t_met)
    story.append(Spacer(1, 0.35 * cm))
    story.append(card_box([
        Paragraph("Roles Scrum Aplicados en el Equipo", st['card_title']),
        Paragraph("• <b>Product Owner:</b> Docente guía (requerimientos y criterios de aceptación SGR). &nbsp;&nbsp;• <b>Scrum Master:</b> Emanuel Román Serón (despliegue AWS EC2, arquitectura RBAC y pruebas). &nbsp;&nbsp;• <b>Development Team:</b> Benjamín Antipa (Wireframes, Templates y UX) y Álvaro Obregón (ORM MySQL, ISO 25010 y QA).", st['bullet_slide']),
    ], st, width=25.0 * cm, bg_color="#F0FDF4", border_color="#BBF7D0"))
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 4: TRAZABILIDAD UML Y MODELO DE DATOS (MER)
    # =========================================================================
    slide_header(story, st, "MODELADO DE DATOS · INTEGRIDAD REFERENCIAL 3NF", "4. Trazabilidad UML y Modelo Entidad-Relación Materializado en Código")
    left_4 = [
        card_box([
            Paragraph("Núcleo Transaccional en Django ORM", st['card_title']),
            Paragraph(
                "<font name='Courier' size='6.7'>"
                "class Actividad(models.Model):<br/>"
                "&nbsp;&nbsp;codigo = CharField(max_length=30, unique=True)<br/>"
                "&nbsp;&nbsp;id_delegacion = ForeignKey(Delegacion, SET_NULL)<br/>"
                "&nbsp;&nbsp;id_vecino = ForeignKey(Vecino, SET_NULL)<br/>"
                "&nbsp;&nbsp;ingreso_tubo = BooleanField(default=False)<br/>"
                "&nbsp;&nbsp;id_compromiso = ForeignKey(Compromiso, SET_NULL)<br/>"
                "&nbsp;&nbsp;estado = CharField(choices=5_ESTADOS,<br/>"
                "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default='Ingresado')"
                "</font>",
                st['code_slide']
            ),
        ], st, bg_color="#F8FAFC", border_color="#94A3B8"),
        Spacer(1, 0.3 * cm),
        card_box([
            Paragraph("Defensa Técnica del Diseño Relacional", st['card_title']),
            Paragraph("• <b>4 Apps Modulares:</b> <code>organizacion</code>, <code>actividades</code>, <code>agenda</code> y <code>resultados</code> sin dependencias circulares.", st['bullet_slide']),
            Paragraph("• <b>Integridad Forzada:</b> Códigos automáticos <code>GES-XXXXX</code>, <code>SOC-XXXXX</code>, <code>TUB-XXXXX</code> y <code>EVI-YYYYMMDD-XXXX</code>.", st['bullet_slide']),
            Paragraph("• <b>Migraciones Versionadas:</b> Incluye <code>actividades.0011</code> y <code>agenda.0005</code> activas en MySQL 8.4.13.", st['bullet_slide']),
        ], st, bg_color="#EFF6FF", border_color="#BFDBFE"),
    ]
    right_4 = [
        make_flowable_image(os.path.join(diag_dir, "MER.png"), max_w=12.8 * cm, max_h=12.2 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Modelo Entidad-Relación Oficial (MER.png) mapeado 1:1 en sgr_municipalidad.</i>", st['body_slide']),
    ]
    two_col_slide(story, left_4, right_4)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 5: WIREFRAMES INTERACTIVOS Y MÓDULO GESTIONES (ACTIVIDAD 1)
    # =========================================================================
    slide_header(story, st, "ACTIVIDAD 1 · PROTOTIPO FRONT-END Y REQUERIMIENTOS (25 PTS)", "5. Wireframes Interactivos (8 Mockups) y Registro Unificado de Gestiones")
    left_5 = [
        card_box([
            Paragraph("De Mockup a Sistema Funcional Real", st['card_title']),
            Paragraph("• <b>Galería Web en Producción:</b> <code>http://3.213.246.194/wireframes/</code> con 8 mockups navegables que cubren CU-01 a CU-10.", st['bullet_slide']),
            Paragraph("• <b>Autocompletado AJAX por RUT:</b> Al ingresar el RUT del vecino (<code>/actividades/api/buscar-vecino/</code>), el formulario completa automáticamente nombre, teléfono y dirección.", st['bullet_slide']),
            Paragraph("• <b>Evidencia Fotográfica Simultánea:</b> Permite adjuntar respaldo fotográfico en el mismo acto de creación de la gestión, sin duplicar registros.", st['bullet_slide']),
            Paragraph("• <b>Filtro Unificado sin Duplicidad:</b> El Libro de Gestiones incluye pestaña <code>/actividades/?filtro=tubo</code>, evitando listas redundantes.", st['bullet_slide']),
        ], st, bg_color="#F8FAFC", border_color="#CBD5E1"),
        Spacer(1, 0.3 * cm),
        make_flowable_image(os.path.join(img_dir, "13_wireframe_interactivo.png"), max_w=11.4 * cm, max_h=6.2 * cm),
    ]
    right_5 = [
        make_flowable_image(os.path.join(img_dir, "03_atenciones_lista.png"), max_w=12.6 * cm, max_h=12.0 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Libro General de Gestiones con filtros por tipo, derivación al Tubo y estados unificados.</i>", st['body_slide']),
    ]
    two_col_slide(story, left_5, right_5)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 6: TUBO DE TRABAJO KANBAN DE 5 ESTADOS SINCRONIZADOS
    # =========================================================================
    slide_header(story, st, "CRITERIO 3.1.3 · SISTEMAS CRÍTICOS DEL PROCESO", "6. Tablero Kanban (5 Columnas) y Sincronización Bidireccional 1-a-1")
    left_6 = [
        card_box([
            Paragraph("Sincronización 1-a-1 Gestiones <-> Tubo de Trabajo", st['card_title']),
            Paragraph("• <b>5 Estados Exactos Compartidos:</b> <i>Ingresado</i>, <i>Pendiente</i>, <i>En Proceso</i>, <i>Atrasado</i> y <i>Realizado</i>.", st['bullet_slide']),
            Paragraph("• <b>Coherencia Bidireccional:</b> Editar el estado de una gestión actualiza su tarjeta en Kanban (<code>/agenda/resumen/</code>) y mover la tarjeta actualiza el estado en <code>/actividades/</code>.", st['bullet_slide']),
            Paragraph("• <b>Control por Rol y Detección de Atrasos:</b> Operadores solo mueven sus propias gestiones; plazos vencidos se destacan en columna <i>Atrasadas</i>.", st['bullet_slide']),
        ], st, bg_color="#EFF6FF", border_color="#BFDBFE"),
        Spacer(1, 0.25 * cm),
        card_box([
            Paragraph("Código Real de Sincronización (agenda/views.py)", st['card_title']),
            Paragraph(
                "<font name='Courier' size='6.6'>"
                "mapa_estados = {<br/>"
                "&nbsp;&nbsp;'INGRESADO': 'Ingresado', 'PENDIENTE': 'Pendiente',<br/>"
                "&nbsp;&nbsp;'EN PROCESO': 'En Proceso', 'ATRASADO': 'Atrasado',<br/>"
                "&nbsp;&nbsp;'REALIZADO': 'Realizado'<br/>"
                "}<br/>"
                "compromiso.estado = nuevo_estado; compromiso.save()<br/>"
                "if compromiso.id_actividad:<br/>"
                "&nbsp;&nbsp;compromiso.id_actividad.estado = mapa_estados[nuevo_estado]<br/>"
                "&nbsp;&nbsp;compromiso.id_actividad.save()"
                "</font>",
                st['code_slide']
            ),
        ], st, bg_color="#F8FAFC", border_color="#94A3B8"),
    ]
    right_6 = [
        make_flowable_image(os.path.join(img_dir, "06_tubo_resumen.png"), max_w=12.6 * cm, max_h=12.0 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Tablero Kanban intersectorial en http://3.213.246.194/agenda/resumen/.</i>", st['body_slide']),
    ]
    two_col_slide(story, left_6, right_6)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 7: EVIDENCIAS Y SEMÁFORO DE METAS SGR
    # =========================================================================
    slide_header(story, st, "TRAZABILIDAD Y CONTROL DE RESULTADOS", "7. Bandeja de Evidencias Fotográficas y Semáforo de Metas SGR")
    left_7 = [
        card_box([
            Paragraph("Ciclo Probatorio y Cálculo de Metas", st['card_title']),
            Paragraph("• <b>Bandeja de Evidencias (CU-08):</b> Códigos <code>EVI-YYYYMMDD-XXXX</code> con dictamen Supervisor (<i>Aprobada</i>, <i>Requiere Información</i>, <i>Rechazada</i>).", st['bullet_slide']),
            Paragraph("• <b>Regla de Ponderación:</b> Solo evidencias <i>Aprobadas</i> de naturaleza <i>Cuantitativa</i> suman avance porcentual real en el Semáforo SGR.", st['bullet_slide']),
            Paragraph("• <b>Visibilidad para el Funcionario:</b> Cada operador visualiza su propio avance desde el Dashboard y el acceso directo <b>Mis Metas</b>.", st['bullet_slide']),
        ], st, bg_color="#F0FDF4", border_color="#BBF7D0"),
        Spacer(1, 0.25 * cm),
        make_flowable_image(os.path.join(img_dir, "10_bandeja_evidencias.png"), max_w=11.4 * cm, max_h=6.8 * cm),
    ]
    right_7 = [
        make_flowable_image(os.path.join(img_dir, "09_semaforo_metas.png"), max_w=12.6 * cm, max_h=12.0 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Semáforo de cumplimiento de metas ponderado con tope de ponderación al 100%.</i>", st['body_slide']),
    ]
    two_col_slide(story, left_7, right_7)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 8: CONFIABILIDAD, ÉTICA Y NORMATIVA LEGAL (CRITERIO 3.1.2)
    # =========================================================================
    slide_header(story, st, "CRITERIO 3.1.2 · CONFIABILIDAD, ÉTICA ACM/IEEE Y LEYES CHILENAS", "8. Marco Ético Profesional y Cumplimiento Jurídico Municipal")
    t_ley = Table([
        [Paragraph("<b>INSTRUMENTO / ESTÁNDAR</b>", st['table_hdr']), Paragraph("<b>ARTÍCULOS / PRINCIPIOS CLAVE</b>", st['table_hdr']), Paragraph("<b>EVIDENCIA IMPLEMENTADA EN EL SISTEMA SGR</b>", st['table_hdr'])],
        [Paragraph("<b>Código de Ética<br/>ACM / IEEE-CS</b>", st['table_cell_bold']), Paragraph("Sociedad, Cliente/Empleador, Producto, Juicio, Colegas y Aprendizaje continuo.", st['table_cell']), Paragraph("Transparencia en ayudas vecinales, diseño austero en cloud abierta, code review y testing sin residuos.", st['table_cell'])],
        [Paragraph("<b>Ley N° 21.459<br/>Delitos Informáticos</b>", st['table_cell_bold']), Paragraph("Art. 1 Acceso ilícito; Art. 2 Interceptación; Art. 3 Integridad; Art. 5 Falsificación.", st['table_cell']), Paragraph("Decoradores @login_required + RBAC, correo SMTP TLS, on_delete=RESTRICT/PROTECT y usuario_creador/revisor.", st['table_cell'])],
        [Paragraph("<b>Ley N° 19.628<br/>Datos Personales</b>", st['table_cell_bold']), Paragraph("Protección de la vida privada, finalidad específica y resguardo de datos sensibles.", st['table_cell']), Paragraph("Ocultamiento/enmascaramiento de RUT, teléfono, correo y dirección para usuarios de mínimos privilegios en CRUD y API.", st['table_cell'])],
        [Paragraph("<b>Ley N° 20.880 y<br/>Ley N° 20.285</b>", st['table_cell_bold']), Paragraph("Probidad en la función pública y Transparencia Activa.", st['table_cell']), Paragraph("Trazabilidad completa de compromisos con responsable, plazo en Kanban y evidencia fotográfica auditable.", st['table_cell'])],
    ], colWidths=[5.0 * cm, 7.8 * cm, 12.2 * cm])
    t_ley.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#AD0000")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(t_ley)
    story.append(Spacer(1, 0.35 * cm))
    story.append(card_box([
        Paragraph("Importancia de la Confiabilidad para el Negocio Municipal", st['card_title']),
        Paragraph("Un fallo que extravíe solicitudes FIBE o compromisos territoriales afecta directamente a familias vulnerables y la fe pública. El SGR asegura atomicidad en MySQL 8.4.13, disponibilidad continua vía <code>sgr-django.service</code> y auditoría verificable en cada transición.", st['bullet_slide']),
    ], st, width=25.0 * cm, bg_color="#FFF5F5", border_color="#FECACA"))
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 9: SEGURIDAD RBAC Y OWASP TOP 10 (RÚBRICA 4 - 15 PTS)
    # =========================================================================
    slide_header(story, st, "RÚBRICA 4 (15 PTS) & CRITERIO 3.1.3 · CIBERSEGURIDAD", "9. Control de Acceso RBAC, Protección de Datos y Mitigación OWASP Top 10")
    left_9 = [
        card_box([
            Paragraph("Matriz de Seguridad RBAC (3 Grupos Django)", st['card_title']),
            Paragraph("• <b>Administrador:</b> Alcance comunal, mantenedores completos (incluyendo Usuarios/Roles) y acceso sin restricción.", st['bullet_slide']),
            Paragraph("• <b>Supervisor / Delegado:</b> Restringido a su delegación territorial; valida evidencias y asigna metas.", st['bullet_slide']),
            Paragraph("• <b>Administrativo (Mínimos Privilegios):</b> Solo ve sus gestiones personales y consulta datos sensibles enmascarados.", st['bullet_slide']),
        ], st, bg_color="#EFF6FF", border_color="#BFDBFE"),
        Spacer(1, 0.25 * cm),
        card_box([
            Paragraph("Defensas OWASP Top 10 Implementadas", st['card_title']),
            Paragraph("• <b>A01 Broken Access Control:</b> <code>@login_required</code>, verificación de grupo y bloqueo HTTP 403.", st['bullet_slide']),
            Paragraph("• <b>A02 Cryptographic Failures:</b> Contraseñas PBKDF2-SHA256, tokens HMAC-SHA256 (PIN 6D) y SMTP TLS.", st['bullet_slide']),
            Paragraph("• <b>A03 Injection (SQLi/XSS):</b> ORM parametrizado 100% y auto-escape HTML + CSRF tokens.", st['bullet_slide']),
            Paragraph("• <b>A05 Misconfiguration:</b> Nginx en puerto 80 aislando puerto interno 8000 y <code>ALLOWED_HOSTS</code>.", st['bullet_slide']),
        ], st, bg_color="#F8FAFC", border_color="#CBD5E1"),
    ]
    right_9 = [
        make_flowable_image(os.path.join(img_dir, "02_dashboard_comunal.png"), max_w=12.6 * cm, max_h=12.0 * cm),
        Spacer(1, 0.15 * cm),
        Paragraph("<i>Dashboard diferenciado por rol y delegación activa en producción.</i>", st['body_slide']),
    ]
    two_col_slide(story, left_9, right_9)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 10: CALIDAD ISO/IEC 25010 Y PRUEBAS AUTOMATIZADAS (RÚBRICA 3 - 20 PTS)
    # =========================================================================
    slide_header(story, st, "RÚBRICA 3 (20 PTS) · ISO/IEC 25010 Y CONTROL DE CALIDAD", "10. Estándares de Calidad ISO/IEC 25010 y Suite Idempotente")
    t_iso = Table([
        [Paragraph("<b>CARACTERÍSTICA ISO 25010</b>", st['table_hdr']), Paragraph("<b>IMPLEMENTACIÓN EN EL PROYECTO SGR</b>", st['table_hdr']), Paragraph("<b>EVIDENCIA DE VERIFICACIÓN</b>", st['table_hdr'])],
        [Paragraph("<b>Adecuación Funcional</b>", st['table_cell_bold']), Paragraph("Cobertura total de los 10 Casos de Uso, 16 RF y 5 estados sincronizados.", st['table_cell']), Paragraph("100% verificado en flujos E2E y wireframes.", st['table_cell'])],
        [Paragraph("<b>Eficiencia y Desempeño</b>", st['table_cell_bold']), Paragraph("Nginx sirviendo /static/ y /media/ directo; AJAX sin recarga completa.", st['table_cell']), Paragraph("Respuestas HTTP 200 en nueva instancia EC2.", st['table_cell'])],
        [Paragraph("<b>Fiabilidad</b>", st['table_cell_bold']), Paragraph("Transacciones atómicas ORM, daemon systemd Restart=always y suite sin residuos.", st['table_cell']), Paragraph("test_suite.py: 21 modelos en OK - LIMPIO.", st['table_cell'])],
        [Paragraph("<b>Seguridad</b>", st['table_cell_bold']), Paragraph("RBAC 3 grupos, PBKDF2, HMAC-SHA256, SMTP TLS y ocultamiento de datos sensibles.", st['table_cell']), Paragraph("test_api.py: 6/6 OK + pruebas de bloqueo 403.", st['table_cell'])],
        [Paragraph("<b>Mantenibilidad y Portabilidad</b>", st['table_cell_bold']), Paragraph("4 apps Django MVT, Conventional Commits en GitHub y entorno .env/.venv.", st['table_cell']), Paragraph("Mismo código operativo en Windows y Ubuntu 26.04.1 LTS.", st['table_cell'])],
    ], colWidths=[5.4 * cm, 11.4 * cm, 8.2 * cm])
    t_iso.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(t_iso)
    story.append(Spacer(1, 0.3 * cm))
    story.append(card_box([
        Paragraph("Resultados Certificados de Calidad (Commits Semánticos + Testing)", st['card_title']),
        Paragraph("• <b><code>test_suite.py</code>:</b> Cubre autenticación, mantenedores CRUD, cascada AJAX, ficha social, recuperación PIN/token, metas, evidencias simultáneas, rechazo sin alertas falsas y sincronización 1-a-1 de los 5 estados (<b>21/21 modelos limpios tras ejecución</b>).<br/>• <b><code>test_api.py</code> + OpenAPI:</b> 6/6 pruebas REST/JWT aprobadas y esquema validado con <code>manage.py spectacular --validate</code>.", st['bullet_slide']),
    ], st, width=25.0 * cm, bg_color="#F0FDF4", border_color="#BBF7D0"))
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 11: TRAZABILIDAD DE CASOS DE USO (RÚBRICA 5 - 20 PTS)
    # =========================================================================
    slide_header(story, st, "RÚBRICA 5 (20 PTS) · REFLEJO EN EL PROTOTIPO", "11. Matriz Completa de Trazabilidad: Casos de Uso CU-01 a CU-10")
    t_cu = Table([
        [Paragraph("<b>CU</b>", st['table_hdr']), Paragraph("<b>CASO DE USO</b>", st['table_hdr']), Paragraph("<b>MOCKUP</b>", st['table_hdr']), Paragraph("<b>RUTA EN PRODUCCIÓN (http://3.213.246.194)</b>", st['table_hdr']), Paragraph("<b>CUMPLE</b>", st['table_hdr'])],
        [Paragraph("CU-01", st['table_cell_bold']), Paragraph("Autenticar Usuario (Dual)", st['table_cell']), Paragraph("Mockup 1", st['table_cell']), Paragraph("/login/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-02", st['table_cell_bold']), Paragraph("Recuperar Clave con PIN 6D + Token", st['table_cell']), Paragraph("Mockup 1", st['table_cell']), Paragraph("/recuperar/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-03", st['table_cell_bold']), Paragraph("Administrar Usuarios y Grupos RBAC", st['table_cell']), Paragraph("Mockup 7", st['table_cell']), Paragraph("/mantenedores/usuarios/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-04", st['table_cell_bold']), Paragraph("Administrar Catálogos Municipales", st['table_cell']), Paragraph("Mockup 7", st['table_cell']), Paragraph("/mantenedores/delegaciones/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-05", st['table_cell_bold']), Paragraph("Registrar Gestión Unificada (RUT AJAX)", st['table_cell']), Paragraph("Mockup 3", st['table_cell']), Paragraph("/actividades/nueva/ y /actividades/?filtro=tubo", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-06", st['table_cell_bold']), Paragraph("Gestionar Ficha Social FIBE", st['table_cell']), Paragraph("Mockup 5", st['table_cell']), Paragraph("/actividades/social/nueva/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-07", st['table_cell_bold']), Paragraph("Tubo Kanban 5 Estados Sincronizados", st['table_cell']), Paragraph("Mockup 4", st['table_cell']), Paragraph("/agenda/resumen/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-08", st['table_cell_bold']), Paragraph("Cargar y Dictaminar Evidencias (EVI)", st['table_cell']), Paragraph("Mockup 8", st['table_cell']), Paragraph("/actividades/evidencias/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-09", st['table_cell_bold']), Paragraph("Dashboards RBAC, Semáforo y Mis Metas", st['table_cell']), Paragraph("Mockup 2 y 6", st['table_cell']), Paragraph("/ y /resultados/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
        [Paragraph("CU-10", st['table_cell_bold']), Paragraph("Exportar Reportes Operativos Excel", st['table_cell']), Paragraph("Mockup 7", st['table_cell']), Paragraph("/mantenedores/.../exportar/", st['table_cell']), Paragraph("100%", st['table_cell_bold'])],
    ], colWidths=[2.0 * cm, 7.6 * cm, 3.0 * cm, 10.2 * cm, 2.2 * cm])
    t_cu.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#AD0000")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_cu)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 12: GUION DE DEFENSA (10 MIN) Y CIERRE
    # =========================================================================
    slide_header(story, st, "DEFENSA PRESENCIAL · MÁXIMO 10 MINUTOS", "12. Cronograma de Demostración en Vivo y Conclusiones")
    t_def = Table([
        [Paragraph("<b>TRAMO</b>", st['table_hdr']), Paragraph("<b>FOCO DE EXPOSICIÓN</b>", st['table_hdr']), Paragraph("<b>DEMOSTRACIÓN EN VIVO (http://3.213.246.194/)</b>", st['table_hdr'])],
        [Paragraph("Min 01-02", st['table_cell_bold']), Paragraph("Contexto, Cloud IaaS/SaaS y Scrum+Cascada", st['table_cell']), Paragraph("Explicar nueva instancia AWS EC2 (Nginx + Ubuntu 26.04.1 + MySQL 8.4.13) y arquitectura MVT.", st['table_cell'])],
        [Paragraph("Min 03-04", st['table_cell_bold']), Paragraph("Calidad ISO 25010, Ética y Leyes 21.459 / 19.628", st['table_cell']), Paragraph("Mostrar cumplimiento normativo y protección de datos sensibles para mínimos privilegios.", st['table_cell'])],
        [Paragraph("Min 05-06", st['table_cell_bold']), Paragraph("Autenticación RBAC y Dashboards", st['table_cell']), Paragraph("Ingresar como admin (vista comunal) y verificar bloqueo HTTP 403 en cuenta operativa.", st['table_cell'])],
        [Paragraph("Min 07-08", st['table_cell_bold']), Paragraph("Gestiones, Evidencias, Kanban 5 Estados y Metas", st['table_cell']), Paragraph("Crear gestión con RUT AJAX + foto, filtrar en /actividades/?filtro=tubo y mover en Kanban.", st['table_cell'])],
        [Paragraph("Min 09-10", st['table_cell_bold']), Paragraph("Recuperación SMTP Gmail, Pruebas y Cierre", st['table_cell']), Paragraph("Flujo PIN 6D en /recuperar/, exhibir test_suite.py (21 modelos limpios) y responder preguntas.", st['table_cell'])],
    ], colWidths=[2.5 * cm, 7.2 * cm, 15.3 * cm])
    t_def.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1E3A8A")),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_def)
    story.append(Spacer(1, 0.35 * cm))
    story.append(card_box([
        Paragraph("Conclusión Final (100/100 Puntos de Rúbrica)", st['card_title']),
        Paragraph(
            "• <b>Prototipo real en producción:</b> Operativo en <code>http://3.213.246.194/</code> con wireframes interactivos en <code>/wireframes/</code> y base de datos auditable en <code>/phpmyadmin/</code>.<br/>"
            "• <b>Trazabilidad integral:</b> Cada Caso de Uso (CU-01 a CU-10), requisito funcional/no funcional, estándar ISO/IEC 25010 y salvaguarda OWASP/Ley 21.459 está verificado en código y pruebas.",
            st['bullet_slide']
        ),
    ], st, width=25.0 * cm, bg_color="#FFF5F5", border_color="#FECACA"))

    doc.build(story, canvasmaker=IngSwSlideCanvas)
    print(f"Presentacion PDF generada exitosamente en: {output_pdf_path}")


if __name__ == "__main__":
    build_ing_sw_presentation()
