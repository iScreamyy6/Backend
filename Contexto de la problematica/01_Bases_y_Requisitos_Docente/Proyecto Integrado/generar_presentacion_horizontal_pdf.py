"""
Compilador ReportLab especializado para generar la Presentacion Oficial en Diapositivas Horizontales
en formato Landscape (Letter Horizontal 16:9):
Archivo: PRESENTACION_DEFENSA_PROYECTO_INTEGRADO_EVA3_SGR.pdf
- 15 Diapositivas independientes ordenadas estrategicamente
- Incorporacion de PANTALLAZOS REALES DEL SISTEMA DESARROLLADO (alta resolucion)
- Diagramas relacionales MER, fragmentos de codigo fuente y formulas matematicas
"""

import os
import sys
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as PlatypusImage
)
from reportlab.pdfgen import canvas


class LandscapeSlideCanvas(canvas.Canvas):
    """Canvas apaisado con diseno grafico de diapositivas corporativas."""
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
            # Portada: Barras institucionales decorativas
            self.setFillColor(colors.HexColor("#1E3A8A"))
            self.rect(0, h - 0.8 * cm, w, 0.8 * cm, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#AD0000"))
            self.rect(0, h - 1.0 * cm, w, 0.2 * cm, fill=1, stroke=0)

            self.setFillColor(colors.HexColor("#1A252F"))
            self.rect(0, 0, w, 0.8 * cm, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#AD0000"))
            self.rect(0, 0.8 * cm, w, 0.15 * cm, fill=1, stroke=0)
            self.restoreState()
            return

        # Diapositivas interiores (2 a 15)
        # Barra superior
        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#1E3A8A"))
        self.drawString(1.4 * cm, 20.6 * cm, "SISTEMA DE GESTIÓN DE RESULTADOS (SGR) — ILUSTRE MUNICIPALIDAD DE LA SERENA")

        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawRightString(26.5 * cm, 20.6 * cm, "PROYECTO INTEGRADO | EVALUACIÓN 3 UNIDAD 3")

        self.setStrokeColor(colors.HexColor("#AD0000"))
        self.setLineWidth(1.5)
        self.line(1.4 * cm, 20.4 * cm, 26.5 * cm, 20.4 * cm)

        # Pie de diapositiva
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(1.4 * cm, 1.25 * cm, 26.5 * cm, 1.25 * cm)

        self.setFont("Helvetica", 7)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawString(1.4 * cm, 0.85 * cm, "Defensa Oficial — INACAP Sede La Serena | Repositorio: github.com/iScreamyy6/Backend | Servidor AWS: 3.213.246.194:8000")

        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#1E3A8A"))
        page_str = f"Diapositiva {self._pageNumber} de {total_pages}"
        self.drawRightString(26.5 * cm, 0.85 * cm, page_str)

        self.restoreState()


def get_slide_styles():
    styles = getSampleStyleSheet()
    c_primary = colors.HexColor("#AD0000")
    c_dark = colors.HexColor("#1A252F")
    c_blue = colors.HexColor("#1E3A8A")
    c_gray = colors.HexColor("#475569")

    title_slide = ParagraphStyle('TitleSlide', fontName='Helvetica-Bold', fontSize=12, leading=15, textColor=c_blue, spaceAfter=2)
    cat_slide = ParagraphStyle('CatSlide', fontName='Helvetica-Bold', fontSize=7.5, leading=9.5, textColor=c_primary, spaceAfter=3)
    body_slide = ParagraphStyle('BodySlide', fontName='Helvetica', fontSize=7.5, leading=10, textColor=c_dark, spaceAfter=2)
    bullet_slide = ParagraphStyle('BulletSlide', fontName='Helvetica', fontSize=7.2, leading=9.8, textColor=c_dark, leftIndent=6, spaceAfter=2)
    code_slide = ParagraphStyle('CodeSlide', fontName='Courier', fontSize=6.5, leading=8.5, textColor=colors.HexColor("#0f172a"), spaceAfter=2)
    card_title = ParagraphStyle('CardTitle', fontName='Helvetica-Bold', fontSize=7.5, leading=9.5, textColor=c_blue, spaceAfter=2)
    table_cell = ParagraphStyle('TableCell', fontName='Helvetica', fontSize=6.8, leading=8.8, textColor=c_dark)
    table_cell_bold = ParagraphStyle('TableCellBold', fontName='Helvetica-Bold', fontSize=6.8, leading=8.8, textColor=c_blue)
    table_hdr = ParagraphStyle('TableHdr', fontName='Helvetica-Bold', fontSize=7, leading=9, textColor=colors.white)

    cover_inst = ParagraphStyle('CoverInst', fontName='Helvetica-Bold', fontSize=9, leading=12, alignment=1, textColor=c_gray)
    cover_t = ParagraphStyle('CoverT', fontName='Helvetica-Bold', fontSize=17, leading=21, alignment=1, textColor=c_blue, spaceAfter=4)
    cover_sub = ParagraphStyle('CoverSub', fontName='Helvetica-Bold', fontSize=9.5, leading=13, alignment=1, textColor=c_primary, spaceAfter=8)
    cover_desc = ParagraphStyle('CoverDesc', fontName='Helvetica', fontSize=8, leading=11, alignment=1, textColor=c_dark, spaceAfter=12)

    return {
        'title_slide': title_slide, 'cat_slide': cat_slide, 'body_slide': body_slide,
        'bullet_slide': bullet_slide, 'code_slide': code_slide, 'card_title': card_title,
        'table_cell': table_cell, 'table_cell_bold': table_cell_bold, 'table_hdr': table_hdr,
        'cover_inst': cover_inst, 'cover_t': cover_t, 'cover_sub': cover_sub, 'cover_desc': cover_desc
    }


def make_flowable_image(path, max_w=12.6*cm, max_h=12.2*cm):
    """Escala una imagen manteniendo el ratio de aspecto exacto."""
    if not os.path.exists(path):
        return Paragraph(f"<i>[Imagen no encontrada: {os.path.basename(path)}]</i>", getSampleStyleSheet()['Normal'])
    try:
        im = PILImage.open(path)
        w_orig, h_orig = im.size
        ratio = min(max_w / w_orig, max_h / h_orig)
        return PlatypusImage(path, width=w_orig*ratio, height=h_orig*ratio)
    except Exception as e:
        return Paragraph(f"<i>[Error cargando imagen: {e}]</i>", getSampleStyleSheet()['Normal'])


def build_landscape_presentation(output_pdf_path=None):
    if output_pdf_path is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_pdf_path = os.path.join(base_dir, "PRESENTACION_DEFENSA_PROYECTO_INTEGRADO_EVA3_SGR.pdf")

    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=landscape(letter),
        leftMargin=1.3 * cm,
        rightMargin=1.3 * cm,
        topMargin=1.1 * cm,
        bottomMargin=1.1 * cm
    )

    st = get_slide_styles()
    story = []

    # Rutas base de imagenes
    base_proj = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    dir_real = os.path.join(base_proj, "02_Modelamiento_y_Diseno", "Pantallazos_Sistema_Real")
    dir_diagrams = os.path.join(base_proj, "02_Modelamiento_y_Diseno", "Diagramas")

    # =========================================================================
    # DIAPOSITIVA 1: PORTADA INSTITUCIONAL
    # =========================================================================
    story.append(Spacer(1, 0.8 * cm))
    story.append(Paragraph("UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA", st['cover_inst']))
    story.append(Paragraph("ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES | INGENIERÍA EN INFORMÁTICA", ParagraphStyle('SubArea', fontName='Helvetica', fontSize=8, leading=10, alignment=1, textColor=colors.HexColor("#64748B"))))
    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("SISTEMA DE GESTIÓN DE RESULTADOS (SGR)", st['cover_t']))
    story.append(Paragraph("Plataforma de Trazabilidad Territorial y Cumplimiento de Metas Institucionales", st['cover_sub']))
    story.append(Paragraph("Ilustre Municipalidad de La Serena — Evaluación 3 Unidad 3: Proyecto Integrado", st['cover_desc']))

    data_portada = [
        [Paragraph("<b>Docente Evaluadora:</b>", st['table_cell_bold']), Paragraph("Mariavictoria Freites Ayala", st['table_cell']), Paragraph("<b>Entorno Productivo AWS:</b>", st['table_cell_bold']), Paragraph("http://3.213.246.194:8000/", st['table_cell'])],
        [Paragraph("<b>Integrantes del Equipo:</b>", st['table_cell_bold']), Paragraph("<b>Emanuel Román Serón</b> (Scrum Master / Backend & Cloud Architecture)<br/><b>Benjamín Antipa</b> (Development Team / Frontend & UX Logic)<br/><b>Álvaro Obregón</b> (Development Team / Data, Quality & Security)", st['table_cell']), Paragraph("<b>Repositorio Oficial:</b><br/><b>Fecha de Entrega:</b>", st['table_cell_bold']), Paragraph("https://github.com/iScreamyy6/Backend<br/>30 de noviembre de 2026", st['table_cell'])],
    ]
    t_portada = Table(data_portada, colWidths=[4.2*cm, 8.8*cm, 4.0*cm, 8.3*cm])
    t_portada.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_portada)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 2: PROBLEMÁTICA TERRITORIAL Y DESAFÍO MUNICIPAL
    # =========================================================================
    story.append(Paragraph("DIAGNÓSTICO DEL NEGOCIO Y CONTEXTO MUNICIPAL", st['cat_slide']))
    story.append(Paragraph("1. Problemática Territorial y Desafío Municipal en La Serena", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Extensión Geográfica y Población:</b>", st['card_title']),
        Paragraph("• Más de 250.000 habitantes en un territorio comunal disperso, atendido por 6 delegaciones urbanas y rurales (La Antena, Las Compañías, Centro Histórico, La Pampa, Avenida del Mar y Rural Cordillera).", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>El Diagnóstico Crítico (Estado Anterior):</b>", st['card_title']),
        Paragraph("• <b>Aislamiento Operativo:</b> Las delegaciones funcionaban como islas desconectadas sin visibilidad centralizada.", st['bullet_slide']),
        Paragraph("• <b>Vulnerabilidad de Datos:</b> Registro manual en cuadernos de partes y planillas Excel locales, vulnerables a pérdida de información y riesgos de confidencialidad (Ley N° 19.628).", st['bullet_slide']),
        Paragraph("• <b>Pérdida de Compromisos:</b> Solicitudes ciudadanas en terreno sin seguimiento ni técnicos responsables asignados.", st['bullet_slide']),
        Paragraph("• <b>Metas Opacas:</b> Imposibilidad de medir el avance real de las metas institucionales (PMG) con evidencias probatorias.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Objetivo del SGR:</b> Centralizar en una plataforma web y móvil empresarial la atención ciudadana, la trazabilidad barrial y la evaluación de metas.", st['body_slide']),
    ]

    img_p2 = make_flowable_image(os.path.join(dir_real, "01_login.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide2 = Table([[col1, img_p2]], colWidths=[12.6*cm, 12.7*cm])
    t_slide2.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide2)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 3: ARQUITECTURA DE LA SOLUCIÓN Y DASHBOARD COMUNAL
    # =========================================================================
    story.append(Paragraph("SOLUCIÓN INTEGRAL Y VISIÓN EJECUTIVA", st['cat_slide']))
    story.append(Paragraph("2. Arquitectura de la Solución y Panel de Control Comunal", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Centralización de la Gestión Municipal:</b>", st['card_title']),
        Paragraph("• El SGR articula en un solo entorno productivo la atención presencial de vecinos, las inspecciones territoriales y la rendición de cuentas institucional.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Componentes Visibles en Pantalla (Dashboard Real):</b>", st['card_title']),
        Paragraph("• <b>Selector de Delegación Activa:</b> Conmutador en cabecera que permite al supervisor alternar entre su delegación local o la <b>Vista Consolidada Comunal (Todas)</b>.", st['bullet_slide']),
        Paragraph("• <b>Métricas Clave en Tiempo Real:</b> Volumen de atenciones por sector, índice de cumplimiento porcentual y compromisos activos en terreno.", st['bullet_slide']),
        Paragraph("• <b>Menú Lateral Jerarquizado:</b> Acceso restringido por rol a Mantenedores, Atenciones, Tubo de Trabajo, Metas y Evidencias.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Ergonomía:</b> Paleta institucional municipal (#1E3A8A) y cumplimiento estricto de accesibilidad WCAG 2.1 AA.", st['body_slide']),
    ]

    img_p3 = make_flowable_image(os.path.join(dir_real, "02_dashboard_comunal.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide3 = Table([[col1, img_p3]], colWidths=[12.6*cm, 12.7*cm])
    t_slide3.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide3)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 4: MANTENEDORES MAESTROS Y ESTRUCTURA TERRITORIAL
    # =========================================================================
    story.append(Paragraph("ADMINISTRACIÓN Y MODELAMIENTO TERRITORIAL", st['cat_slide']))
    story.append(Paragraph("3. Mantenedores Maestros y Estructura Territorial", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Estructuración Geográfica y Administrativa:</b>", st['card_title']),
        Paragraph("• <b>Delegaciones Municipales:</b> Registro de sedes comunales con código, nombre y comuna.", st['bullet_slide']),
        Paragraph("• <b>Territorios y Sectores:</b> Subdivisión barrial vinculada a cada delegación mediante relaciones en cascada.", st['bullet_slide']),
        Paragraph("• <b>Juntas de Vecinos:</b> Padrón de organizaciones comunitarias con registro de directivas y vigencia jurídica.", st['bullet_slide']),
        Paragraph("• <b>Roles y Usuarios:</b> Perfiles diferenciados según atribuciones legales (Administrador, Supervisor, Funcionario).", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Integridad Referencial Garantizada:</b>", st['card_title']),
        Paragraph("• Claves foráneas protegidas con <code>on_delete=models.PROTECT</code>: ningún territorio o delegación puede eliminarse si tiene atenciones o compromisos vinculados.", st['bullet_slide']),
        Paragraph("• <b>Exportación a Excel:</b> Reportería tabular instantánea para auditorías.", st['bullet_slide']),
    ]

    img_p4 = make_flowable_image(os.path.join(dir_real, "11_mantenedor_delegaciones.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide4 = Table([[col1, img_p4]], colWidths=[12.6*cm, 12.7*cm])
    t_slide4.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide4)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 5: PADRÓN VECINAL Y VALIDACIÓN DE RUT (MÓDULO 11)
    # =========================================================================
    story.append(Paragraph("IDENTIFICACIÓN CIUDADANA Y VALIDACIONES", st['cat_slide']))
    story.append(Paragraph("4. Padrón Vecinal y Validación Algorítmica de RUT (Módulo 11)", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Padrón de Vecinos Normalizado:</b>", st['card_title']),
        Paragraph("• Base de datos ciudadana unificada con restricción de unicidad estricta en el RUT (<code>unique=True</code>).", st['bullet_slide']),
        Paragraph("• Indexación con <code>db_index=True</code> para búsquedas instantáneas en ventanilla.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Validación Algorítmica Dual (Módulo 11):</b>", st['card_title']),
        Paragraph("• <b>En Cliente:</b> Validación inmediata en JavaScript con formateo automático de puntos y guion.", st['bullet_slide']),
        Paragraph("• <b>En Servidor:</b> Método <code>clean_rut()</code> en formularios Django que recalcula el dígito verificador:", st['bullet_slide']),
        Spacer(1, 0.05 * cm),
        Paragraph("<code>suma = sum(int(d)*m for d,m in zip(reversed(cuerpo), [2,3,4,5,6,7]*3))<br/>esperado = 11 - (suma % 11)<br/>dv_calc = 'K' if esperado==10 else '0' if esperado==11 else str(esperado)<br/>if dv != dv_calc: raise ValidationError('RUT Inválido')</code>", st['code_slide']),
    ]

    img_p5 = make_flowable_image(os.path.join(dir_real, "12_mantenedor_vecinos.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide5 = Table([[col1, img_p5]], colWidths=[12.6*cm, 12.7*cm])
    t_slide5.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide5)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 6: VENTANILLA ÚNICA Y CASCADA AJAX
    # =========================================================================
    story.append(Paragraph("OPERACIÓN EN VENTANILLA Y CAPTURA ÁGIL", st['cat_slide']))
    story.append(Paragraph("5. Ventanilla Única de Atenciones Ciudadanas (Folios ATC)", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Atención Eficiente en Menos de 90 Segundos:</b>", st['card_title']),
        Paragraph("• Búsqueda predictiva del vecino por RUT; si no existe, modal de registro rápido en la misma pantalla.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Selectores en Cascada Asíncrona (AJAX):</b>", st['card_title']),
        Paragraph("• Al seleccionar el <i>Tipo de Atención</i> (Social, Aseo y Ornato, Seguridad), se dispara una llamada <code>fetch</code> a <code>/api/subatenciones/</code> que repuebla dinámicamente el selector de subatenciones sin recargar la página.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Emisión de Folio Institucional:</b>", st['card_title']),
        Paragraph("• Generación automática de código unívoco <code>ATC-XXXXX</code> para comprobante vecinal.", st['bullet_slide']),
        Paragraph("• Derivación inmediata hacia cuadrillas de terreno o ficha de ayuda social.", st['bullet_slide']),
    ]

    img_p6 = make_flowable_image(os.path.join(dir_real, "04_atencion_crear.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide6 = Table([[col1, img_p6]], colWidths=[12.6*cm, 12.7*cm])
    t_slide6.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide6)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 7: BANDEJA CENTRALIZADA DE ATENCIONES CIUDADANAS
    # =========================================================================
    story.append(Paragraph("TRAZABILIDAD Y MONITOREO DE DEMANDAS", st['cat_slide']))
    story.append(Paragraph("6. Bandeja Centralizada de Atenciones y Seguimiento", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Registro Histórico y Auditoría Vecinal:</b>", st['card_title']),
        Paragraph("• Bandeja unificada con el histórico completo de atenciones realizadas en la comuna.", st['bullet_slide']),
        Paragraph("• Búsqueda por folio, RUT de vecino, fecha y delegación ejecutante.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Segmentación Operativa por Estado:</b>", st['card_title']),
        Paragraph("• Badges con código semántico de colores: <i>Ingresada</i>, <i>Derivada a Terreno</i>, <i>Finalizada</i>.", st['bullet_slide']),
        Paragraph("• <b>Exportación a Planilla Excel:</b> Permite a los directores descargar la nómina de atenciones por rango de fechas para rendiciones al Concejo Municipal.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Aislamiento Territorial:</b> El funcionario operativo solo visualiza las atenciones correspondientes a su delegación activa.", st['body_slide']),
    ]

    img_p7 = make_flowable_image(os.path.join(dir_real, "03_atenciones_lista.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide7 = Table([[col1, img_p7]], colWidths=[12.6*cm, 12.7*cm])
    t_slide7.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide7)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 8: TUBO DE TRABAJO: AGENDA DE COMPROMISOS EN TERRENO
    # =========================================================================
    story.append(Paragraph("DESPLIEGUE OPERATIVO Y TRABAJO EN TERRENO", st['cat_slide']))
    story.append(Paragraph("7. Tubo de Trabajo: Agenda de Compromisos en Terreno", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Gestión de Compromisos Territoriales:</b>", st['card_title']),
        Paragraph("• Canaliza los compromisos adquiridos en asambleas comunitarias, operativos de aseo y reparaciones de infraestructura barrial.", st['bullet_slide']),
        Paragraph("• Cada tarea cuenta con código unívoco <code>TUB-XXXXX</code>, técnico responsable asignado, sector vecinal y fecha límite de cumplimiento.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Detección Automática de Atrasos:</b>", st['card_title']),
        Paragraph("• Regla automática del sistema: si <code>fecha_compromiso < hoy and estado != 'REALIZADO'</code>, el sistema marca el compromiso con badge <i>Atrasado</i> en rojo.", st['bullet_slide']),
        Paragraph("• Permite a los supervisores reasignar cuadrillas antes de incumplir los plazos municipales.", st['bullet_slide']),
    ]

    img_p8 = make_flowable_image(os.path.join(dir_real, "05_tubo_trabajo.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide8 = Table([[col1, img_p8]], colWidths=[12.6*cm, 12.7*cm])
    t_slide8.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide8)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 9: TABLERO DE TRABAJO Y SINCRONIZACIÓN
    # =========================================================================
    story.append(Paragraph("TABLERO INTERACTIVO Y SINCRONIZACIÓN TRANSACCIONAL", st['cat_slide']))
    story.append(Paragraph("8. Tablero de Trabajo y Sincronización Transaccional", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Flujo Operativo de 4 Columnas:</b>", st['card_title']),
        Paragraph("• <b>Por Iniciar:</b> Tarea agendada pendiente de salida a terreno.", st['bullet_slide']),
        Paragraph("• <b>En Proceso:</b> Cuadrilla ejecutando obras en el barrio.", st['bullet_slide']),
        Paragraph("• <b>En Espera:</b> Pausada por insumos o respuesta de terceros.", st['bullet_slide']),
        Paragraph("• <b>Realizado:</b> Obra concluida con evidencia fotográfica adjunta.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Sincronización Bidireccional Transaccional:</b>", st['card_title']),
        Paragraph("• Al cambiar el estado de un compromiso en el tablero, la entidad <code>Gestion</code> asociada actualiza su estado de inmediato en MySQL bajo <code>@transaction.atomic</code>, garantizando cero discrepancias entre áreas.", st['bullet_slide']),
    ]

    img_p9 = make_flowable_image(os.path.join(dir_real, "06_tubo_resumen.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide9 = Table([[col1, img_p9]], colWidths=[12.6*cm, 12.7*cm])
    t_slide9.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide9)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 10: GESTOR SOCIAL: TRAMITACIÓN MULTI-ETAPA
    # =========================================================================
    story.append(Paragraph("ATENCIÓN SOCIAL Y CASOS DE VULNERABILIDAD", st['cat_slide']))
    story.append(Paragraph("9. Módulo de Gestor Social: Tramitación Multi-Etapa", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Atención Rigurosa de Familias Vulnerables:</b>", st['card_title']),
        Paragraph("• Gestión de subsidios de emergencia, mediaguas, canastas y ayudas técnicas para vecinos en situación de necesidad manifiesta.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Protocolo Multi-Fase Estandarizado:</b>", st['card_title']),
        Paragraph("<b>1. Recepción:</b> Ingreso de demanda vecinal y acreditación RSH.", st['bullet_slide']),
        Paragraph("<b>2. Visita Domiciliaria:</b> Agendamiento de inspección en terreno del asistente social con georreferenciación.", st['bullet_slide']),
        Paragraph("<b>3. Informe Socioeconómico:</b> Justificación técnica del caso.", st['bullet_slide']),
        Paragraph("<b>4. Dictamen y Entrega:</b> Resolución fundada y acta firmada.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Protección de Datos:</b> Confidencialidad estricta conforme a Ley 19.628.", st['body_slide']),
    ]

    img_p10 = make_flowable_image(os.path.join(dir_real, "07_gestor_social.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide10 = Table([[col1, img_p10]], colWidths=[12.6*cm, 12.7*cm])
    t_slide10.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide10)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 11: BASE DE DATOS RELACIONAL Y MODELO MER (3FN)
    # =========================================================================
    story.append(Paragraph("INGENIERÍA DE DATOS Y NORMALIZACIÓN", st['cat_slide']))
    story.append(Paragraph("10. Base de Datos Relacional y Modelo MER (MySQL 8.0 en 3FN)", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Normalización Estricta en 3FN:</b>", st['card_title']),
        Paragraph("• 18 tablas relacionales que eliminan redundancias y dependencias transitivas entre entidades geográficas, vecinales y operativas.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Integridad Referencial y Restricciones:</b>", st['card_title']),
        Paragraph("• Relaciones maestras protegidas con <code>PROTECT</code> (impide eliminación accidental de registros en auditorías).", st['bullet_slide']),
        Paragraph("• Restricciones de unicidad en RUT, códigos de gestión y combinación (funcionario, meta, trimestre).", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Optimización mediante Índices:</b>", st['card_title']),
        Paragraph("• Columnas indexadas con <code>db_index=True</code> para respuestas en milisegundos en dashboards comunales.", st['bullet_slide']),
    ]

    img_p11 = make_flowable_image(os.path.join(dir_diagrams, "MER.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide11 = Table([[col1, img_p11]], colWidths=[12.6*cm, 12.7*cm])
    t_slide11.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide11)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 12: ASIGNACIÓN DE METAS Y PONDERACIÓN
    # =========================================================================
    story.append(Paragraph("EVALUACIÓN INSTITUCIONAL Y CÁLCULO DE METAS", st['cat_slide']))
    story.append(Paragraph("11. Asignación de Metas a Funcionarios y Reglas de Ponderación", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Regla de Oro: Sumatoria de Ponderaciones <= 100%:</b>", st['card_title']),
        Paragraph("• La suma de ponderaciones asignadas a un funcionario debe ser exactamente igual a 100%. Si un supervisor ingresa una asignación con suma acumulada > 100%, el sistema bloquea con <code>ValidationError</code>.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Validaciones Obligatorias de Negocio:</b>", st['card_title']),
        Paragraph("• <b>Meta Cuantitativa Positiva:</b> Exige un valor estrictamente mayor a 0.", st['bullet_slide']),
        Paragraph("• <b>Vigencia Trimestral:</b> Solo permite asignación en períodos activos.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Fórmulas Matemáticas Oficiales:</b>", st['card_title']),
        Paragraph("<code>Avance (%) = min(100, (Evidencias_Aprobadas / Meta) * 100)<br/>Cumplimiento = Sumatoria(Avance_i * Ponderacion_i / 100)</code>", st['code_slide']),
    ]

    img_p12 = make_flowable_image(os.path.join(dir_real, "08_metas_asignaciones.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide12 = Table([[col1, img_p12]], colWidths=[12.6*cm, 12.7*cm])
    t_slide12.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide12)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 13: BANDEJA DE EVIDENCIAS Y DICTAMEN
    # =========================================================================
    story.append(Paragraph("AUDITORÍA PROBATORIA Y DICTAMEN SUPERVISOR", st['cat_slide']))
    story.append(Paragraph("12. Bandeja de Evidencias Probatorias y Dictamen Supervisor", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Flujo de Auditoría de Terreno:</b>", st['card_title']),
        Paragraph("• Toda labor realizada por cuadrillas exige subir un archivo probatorio (fotografía de obra, acta vecinal o informe técnico).", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Dictamen Obligatorio del Supervisor:</b>", st['card_title']),
        Paragraph("• <b>Aprobar:</b> Valida la labor realizada e incrementa la meta cuantitativa en +1.", st['bullet_slide']),
        Paragraph("• <b>Devolver:</b> Exige subsanación con observación obligatoria; el funcionario sobreescribe el archivo sin duplicar registros.", st['bullet_slide']),
        Paragraph("• <b>Rechazar:</b> Desestima la evidencia por inconsistencia técnica.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Evidencias Cualitativas:</b> Aportan soporte normativo sin distorsionar el cálculo numérico de la meta.", st['body_slide']),
    ]

    img_p13 = make_flowable_image(os.path.join(dir_real, "10_bandeja_evidencias.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide13 = Table([[col1, img_p13]], colWidths=[12.6*cm, 12.7*cm])
    t_slide13.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide13)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 14: SEMÁFORO COMUNAL Y API RESTFUL (SWAGGER)
    # =========================================================================
    story.append(Paragraph("BUSINESS INTELLIGENCE E INTEROPERABILIDAD", st['cat_slide']))
    story.append(Paragraph("13. Cuadro de Mando Ejecutivo, Semáforo Comunal y Swagger UI", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Semáforo Comunal Institucional:</b>", st['card_title']),
        Paragraph("• <b>VERDE:</b> Cumplimiento ponderado >= 75%.", st['bullet_slide']),
        Paragraph("• <b>AMARILLO:</b> Cumplimiento entre 50% y 74.9%.", st['bullet_slide']),
        Paragraph("• <b>ROJO:</b> Cumplimiento crítico inferior al 50%.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Interoperabilidad con API RESTful:</b>", st['card_title']),
        Paragraph("• Autenticación moderna con tokens SimpleJWT (Access + Refresh).", st['bullet_slide']),
        Paragraph("• Documentación viva Swagger UI OpenAPI 3.0 en <code>/api/swagger/</code>.", st['bullet_slide']),
        Paragraph("• <b>Serializadores Diferenciados:</b> Enmascaramiento de datos personales de vecinos para operadores según Ley N° 19.628.", st['bullet_slide']),
    ]

    img_p14 = make_flowable_image(os.path.join(dir_real, "09_semaforo_metas.png"), max_w=12.5*cm, max_h=12.0*cm)
    t_slide14 = Table([[col1, img_p14]], colWidths=[12.6*cm, 12.7*cm])
    t_slide14.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide14)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 15: DESPLIEGUE EN AWS, TESTING Y CONCLUSIONES
    # =========================================================================
    story.append(Paragraph("CALIDAD CERTIFICADA Y CIERRE DE LA EXPOSICIÓN", st['cat_slide']))
    story.append(Paragraph("14. Despliegue en AWS EC2, Calidad Certificada y Conclusiones", st['title_slide']))
    story.append(Spacer(1, 0.15 * cm))

    col1 = [
        Paragraph("<b>Despliegue Productivo en AWS EC2 (Operativo al 100%):</b>", st['card_title']),
        Paragraph("• Ubuntu Server 22.04 LTS en IP <code>3.213.246.194:8000</code>.", st['bullet_slide']),
        Paragraph("• Nginx (Reverse Proxy) + Gunicorn (WSGI Daemon) + MySQL 8.0.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Certificación de Pruebas Automatizadas (<code>test_suite.py</code>):</b>", st['card_title']),
        Paragraph("• 12 casos de prueba críticos (autenticación, validación ponderación >100%, tokens criptográficos, dictamen y aislamiento territorial): <b>100% APROBADOS (0 Fallos)</b>.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Hoja de Ruta (Mejora Continua):</b>", st['card_title']),
        Paragraph("• P1: Caché Redis | P2: Notificaciones WhatsApp | P3: PWA Rural.", st['bullet_slide']),
    ]

    data_cierre = [
        [Paragraph("<b>¡MUCHAS GRACIAS POR SU ATENCIÓN!</b>", st['table_hdr'])],
        [Paragraph("<b>SISTEMA DE GESTIÓN DE RESULTADOS (SGR)</b><br/>Ilustre Municipalidad de La Serena<br/><br/><b>Equipo Expositor:</b><br/>• Emanuel Román Serón<br/>• Benjamín Antipa<br/>• Álvaro Obregón<br/><br/><i>El sistema se encuentra 100% operativo en AWS. Quedamos a su disposición para la ronda de preguntas y la demostración práctica posterior.</i>", st['table_cell'])],
    ]
    t_cierre = Table(data_cierre, colWidths=[12.0*cm])
    t_cierre.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))

    t_slide15 = Table([[col1, t_cierre]], colWidths=[12.6*cm, 12.7*cm])
    t_slide15.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP')]))
    story.append(t_slide15)

    doc.build(story, canvasmaker=LandscapeSlideCanvas)
    print(f"Presentacion horizontal generada exitosamente en: {output_pdf_path}")


if __name__ == '__main__':
    build_landscape_presentation()
