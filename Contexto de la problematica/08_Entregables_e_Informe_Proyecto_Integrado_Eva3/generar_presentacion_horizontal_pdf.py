"""
Compilador ReportLab especializado para generar la Presentacion Oficial en Diapositivas Horizontales
en formato Landscape (Letter Horizontal):
Archivo de salida: PRESENTACION_DEFENSA_PROYECTO_INTEGRADO_EVA3_SGR.pdf
- 15 Diapositivas independientes (1 pagina por diapositiva)
- Formato apaisado 16:9 / Landscape (27.94 cm x 21.59 cm)
- Incorporacion de capturas de pantalla reales, esquemas, formulas y codigo
"""

import os
import sys
from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable, Image as PlatypusImage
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
            # Portada: Barra superior decorativa
            self.setFillColor(colors.HexColor("#1E3A8A"))
            self.rect(0, h - 0.8 * cm, w, 0.8 * cm, fill=1, stroke=0)
            self.setFillColor(colors.HexColor("#AD0000"))
            self.rect(0, h - 1.0 * cm, w, 0.2 * cm, fill=1, stroke=0)

            # Barra inferior decorativa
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
        self.line(1.4 * cm, 1.3 * cm, 26.5 * cm, 1.3 * cm)

        self.setFont("Helvetica", 7)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawString(1.4 * cm, 0.9 * cm, "Defensa Oficial — INACAP Sede La Serena | Repositorio: github.com/iScreamyy6/Backend | AWS: 3.213.246.194:8000")

        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#1E3A8A"))
        page_str = f"Diapositiva {self._pageNumber} de {total_pages}"
        self.drawRightString(26.5 * cm, 0.9 * cm, page_str)

        self.restoreState()


def get_slide_styles():
    styles = getSampleStyleSheet()
    c_primary = colors.HexColor("#AD0000")
    c_dark = colors.HexColor("#1A252F")
    c_blue = colors.HexColor("#1E3A8A")
    c_gray = colors.HexColor("#475569")

    title_slide = ParagraphStyle('TitleSlide', fontName='Helvetica-Bold', fontSize=13, leading=16, textColor=c_blue, spaceAfter=2)
    cat_slide = ParagraphStyle('CatSlide', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=c_primary, spaceAfter=4)
    body_slide = ParagraphStyle('BodySlide', fontName='Helvetica', fontSize=7.5, leading=10.5, textColor=c_dark, spaceAfter=3)
    bullet_slide = ParagraphStyle('BulletSlide', fontName='Helvetica', fontSize=7.5, leading=10.5, textColor=c_dark, leftIndent=8, spaceAfter=3)
    code_slide = ParagraphStyle('CodeSlide', fontName='Courier', fontSize=6.5, leading=8.5, textColor=colors.HexColor("#0f172a"), spaceAfter=2)
    card_title = ParagraphStyle('CardTitle', fontName='Helvetica-Bold', fontSize=8, leading=10, textColor=c_blue, spaceAfter=2)
    table_cell = ParagraphStyle('TableCell', fontName='Helvetica', fontSize=7, leading=9, textColor=c_dark)
    table_cell_bold = ParagraphStyle('TableCellBold', fontName='Helvetica-Bold', fontSize=7, leading=9, textColor=c_blue)
    table_hdr = ParagraphStyle('TableHdr', fontName='Helvetica-Bold', fontSize=7, leading=9, textColor=colors.white)

    cover_inst = ParagraphStyle('CoverInst', fontName='Helvetica-Bold', fontSize=9, leading=12, alignment=1, textColor=c_gray)
    cover_t = ParagraphStyle('CoverT', fontName='Helvetica-Bold', fontSize=18, leading=22, alignment=1, textColor=c_blue, spaceAfter=4)
    cover_sub = ParagraphStyle('CoverSub', fontName='Helvetica-Bold', fontSize=10, leading=14, alignment=1, textColor=c_primary, spaceAfter=10)
    cover_desc = ParagraphStyle('CoverDesc', fontName='Helvetica', fontSize=8.5, leading=12, alignment=1, textColor=c_dark, spaceAfter=15)

    return {
        'title_slide': title_slide, 'cat_slide': cat_slide, 'body_slide': body_slide,
        'bullet_slide': bullet_slide, 'code_slide': code_slide, 'card_title': card_title,
        'table_cell': table_cell, 'table_cell_bold': table_cell_bold, 'table_hdr': table_hdr,
        'cover_inst': cover_inst, 'cover_t': cover_t, 'cover_sub': cover_sub, 'cover_desc': cover_desc
    }


def make_flowable_image(path, max_w=12.5*cm, max_h=13.0*cm):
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

    # Documento apaisado (Landscape Letter)
    doc = SimpleDocTemplate(
        output_pdf_path,
        pagesize=landscape(letter),
        leftMargin=1.4 * cm,
        rightMargin=1.4 * cm,
        topMargin=1.2 * cm,
        bottomMargin=1.2 * cm
    )

    st = get_slide_styles()
    story = []

    # Rutas base de imagenes
    base_proj = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    dir_mockups = os.path.join(base_proj, "02_Modelamiento_y_Diseno", "Mockups_Galeria")
    dir_diagrams = os.path.join(base_proj, "02_Modelamiento_y_Diseno", "Diagramas")
    dir_doc_imgs = os.path.join(base_proj, "01_Bases_y_Requisitos_Docente", "imagenes_pdf")

    # =========================================================================
    # DIAPOSITIVA 1: PORTADA INSTITUCIONAL
    # =========================================================================
    story.append(Spacer(1, 1.0 * cm))
    story.append(Paragraph("UNIVERSIDAD TECNOLÓGICA DE CHILE INACAP — SEDE LA SERENA", st['cover_inst']))
    story.append(Paragraph("ÁREA INFORMÁTICA, CIBERSEGURIDAD Y TELECOMUNICACIONES | CARRERA INGENIERÍA EN INFORMÁTICA", ParagraphStyle('SubArea', fontName='Helvetica', fontSize=8, leading=10, alignment=1, textColor=colors.HexColor("#64748B"))))
    story.append(Spacer(1, 0.6 * cm))

    story.append(Paragraph("SISTEMA DE GESTIÓN DE RESULTADOS (SGR)", st['cover_t']))
    story.append(Paragraph("Plataforma de Trazabilidad Territorial y Cumplimiento de Metas Institucionales", st['cover_sub']))
    story.append(Paragraph("Ilustre Municipalidad de La Serena — Evaluación 3 Unidad 3: Proyecto Integrado", st['cover_desc']))

    data_portada = [
        [Paragraph("<b>Docente Evaluadora:</b>", st['table_cell_bold']), Paragraph("Mariavictoria Freites Ayala", st['table_cell']), Paragraph("<b>Entorno AWS EC2:</b>", st['table_cell_bold']), Paragraph("http://3.213.246.194:8000/", st['table_cell'])],
        [Paragraph("<b>Integrantes del Equipo:</b>", st['table_cell_bold']), Paragraph("<b>Emanuel Román Serón</b> (Scrum Master / Backend & Cloud)<br/><b>Benjamín Antipa</b> (Development Team / Frontend & UX)<br/><b>Álvaro Obregón</b> (Development Team / Data & Quality)", st['table_cell']), Paragraph("<b>Repositorio Oficial:</b><br/><b>Fecha de Entrega:</b>", st['table_cell_bold']), Paragraph("github.com/iScreamyy6/Backend<br/>30 de noviembre de 2026", st['table_cell'])],
    ]
    t_portada = Table(data_portada, colWidths=[4.2*cm, 8.5*cm, 4.0*cm, 8.3*cm])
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
    # DIAPOSITIVA 2: CONTEXTO MUNICIPAL Y PROBLEMÁTICA TERRITORIAL
    # =========================================================================
    story.append(Paragraph("DIAGNÓSTICO MUNICIPAL Y ALCANCE ESTRATÉGICO", st['cat_slide']))
    story.append(Paragraph("1. Contexto Comunal y Problemática Territorial", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Dispersión Geográfica de La Serena:</b>", st['card_title']),
        Paragraph("• Más de 250.000 habitantes distribuidos en 6 delegaciones urbanas y rurales (La Antena, Las Compañías, Centro, La Pampa, Avenida del Mar y Rural Cordillera).", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>El Problema Crítico (Diagnóstico Anterior):</b>", st['card_title']),
        Paragraph("• <b>Fragmentación Operativa:</b> Delegaciones funcionando como islas sin comunicación.", st['bullet_slide']),
        Paragraph("• <b>Vulnerabilidad de Datos:</b> Registro manual en cuadernos y planillas Excel locales, vulnerables a pérdidas y fallos de privacidad (Ley N° 19.628).", st['bullet_slide']),
        Paragraph("• <b>Pérdida de Trazabilidad:</b> Compromisos en terreno sin responsables ni fechas límite.", st['bullet_slide']),
        Paragraph("• <b>Metas Opacas:</b> Imposibilidad de medir el avance real del PMG con evidencias probatorias.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Objetivo del Proyecto:</b>", st['card_title']),
        Paragraph("• Centralizar la atención ciudadana, el despliegue territorial y la evaluación de metas con semáforo en tiempo real sobre una arquitectura web y móvil empresarial desplegada en AWS.", st['bullet_slide']),
    ]

    img_p2 = make_flowable_image(os.path.join(dir_mockups, "Resumen.png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide2 = Table([[col1, img_p2]], colWidths=[12.6*cm, 12.4*cm])
    t_slide2.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide2)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 3: ARQUITECTURA FUNCIONAL: MÓDULOS DEL NEGOCIO
    # =========================================================================
    story.append(Paragraph("SOLUCIÓN INTEGRAL Y PROCESOS DE NEGOCIO", st['cat_slide']))
    story.append(Paragraph("2. Arquitectura Funcional: Módulos del Sistema SGR", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Los 5 Módulos Principales del Sistema:</b>", st['card_title']),
        Paragraph("<b>1. Atenciones Ciudadanas:</b> Ventanilla única de registro vecinal con validación algorítmica de RUT (Módulo 11) y emisión de folio único <code>ATC-XXXXX</code>.", st['bullet_slide']),
        Paragraph("<b>2. Tubo de Trabajo (Kanban):</b> Gestión visual de compromisos comunitarios con detección automática de atrasos y reasignación ágil de técnicos.", st['bullet_slide']),
        Paragraph("<b>3. Gestor Social:</b> Protocolo multi-fase para ayudas sociales de emergencia, visitas domiciliarias e informes socioeconómicos fundados.", st['bullet_slide']),
        Paragraph("<b>4. Metas y Semáforo Comunal:</b> Control institucional de cumplimiento con validación estricta de sumatoria de ponderaciones <= 100%.", st['bullet_slide']),
        Paragraph("<b>5. Bandeja de Evidencias:</b> Repositorio auditable con flujo de dictamen supervisor (Aprobar, Devolver, Rechazar).", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Cadena de Valor:</b> Desde la ventanilla del vecino hasta el reporte analítico consolidado para el Alcalde y el Concejo Municipal.", st['body_slide']),
    ]

    img_p3 = make_flowable_image(os.path.join(dir_mockups, "Vista funcionario (Coor DISERCO).png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide3 = Table([[col1, img_p3]], colWidths=[12.6*cm, 12.4*cm])
    t_slide3.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide3)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 4: EXPERIENCIA DE USUARIO, NAVEGACIÓN Y AISLAMIENTO
    # =========================================================================
    story.append(Paragraph("EXPERIENCIA DE USUARIO Y LINEAMIENTOS VISUALES", st['cat_slide']))
    story.append(Paragraph("3. Diseño de Interfaz, Navegación y Aislamiento Territorial", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Lineamientos Estéticos Institucionales:</b>", st['card_title']),
        Paragraph("• <b>Paleta Corporativa:</b> Azul Municipal (#1E3A8A), Azul Marino (#1A252F), Verde Éxito (#10B981) y Rojo Alerta (#AD0000).", st['bullet_slide']),
        Paragraph("• <b>Accesibilidad WCAG 2.1 AA:</b> Contrastes de texto superiores a 4.5:1 y tipografía sans-serif <i>Inter</i> optimizada para lectura en pantallas densas.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Arquitectura de Navegación y Aislamiento:</b>", st['card_title']),
        Paragraph("• <b>Sidebar Persistente:</b> Menú jerarquizado según permisos del rol autenticado.", st['bullet_slide']),
        Paragraph("• <b>Selector de Delegación Activa:</b> Conmutador en el navbar superior que permite a supervisores alternar entre su delegación local o la <b>Vista Consolidada Comunal (Todas)</b> en un clic.", st['bullet_slide']),
        Paragraph("• <b>Diseño Responsivo:</b> Maquetación Mobile-First bajo Bootstrap 5 para uso en terreno desde smartphones y tablets.", st['bullet_slide']),
    ]

    img_p4 = make_flowable_image(os.path.join(dir_mockups, "Resumen de la delegación.png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide4 = Table([[col1, img_p4]], colWidths=[12.6*cm, 12.4*cm])
    t_slide4.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide4)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 5: VENTANILLA ÚNICA DE ATENCIONES Y VALIDACIÓN DE RUT
    # =========================================================================
    story.append(Paragraph("OPERACIÓN Y VALIDACIONES DEL NEGOCIO", st['cat_slide']))
    story.append(Paragraph("4. Ventanilla Única de Atenciones y Validación de RUT (Módulo 11)", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Captura Ágil y Georreferenciada:</b>", st['card_title']),
        Paragraph("• Registro de atenciones vecinales en menos de 90 segundos con asignación de Junta de Vecinos y territorio.", st['bullet_slide']),
        Paragraph("• <b>Cascada Asíncrona AJAX:</b> Al seleccionar el <i>Tipo de Atención</i>, el selector de <i>Subatención</i> se puebla vía <code>/api/subatenciones-cascade/</code> sin recarga de página.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Validación Algorítmica de RUT (Módulo 11):</b>", st['card_title']),
        Paragraph("• Validación dual (JavaScript en cliente y <code>clean_rut()</code> en servidor).", st['bullet_slide']),
        Paragraph("• Bloqueo inmediato ante números adulterados o dígitos verificadores erróneos.", st['bullet_slide']),
        Spacer(1, 0.1 * cm),
        Paragraph("<b>Código de Validación en Servidor:</b>", st['card_title']),
        Paragraph("<code>suma = sum(int(d)*m for d,m in zip(reversed(cuerpo), [2,3,4,5,6,7]*3))<br/>esperado = 11 - (suma % 11)<br/>dv_calc = 'K' if esperado==10 else '0' if esperado==11 else str(esperado)<br/>if dv != dv_calc: raise ValidationError('RUT Inválido')</code>", st['code_slide']),
    ]

    img_p5 = make_flowable_image(os.path.join(dir_mockups, "Vista funcionario (Apoyo Administrativo).png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide5 = Table([[col1, img_p5]], colWidths=[12.6*cm, 12.4*cm])
    t_slide5.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide5)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 6: TUBO DE TRABAJO: TABLERO KANBAN INTERACTIVO
    # =========================================================================
    story.append(Paragraph("GESTIÓN DE OPERACIONES EN TERRENO", st['cat_slide']))
    story.append(Paragraph("5. Tubo de Trabajo: Tablero Kanban Interactivo", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Gestión Visual de Compromisos:</b>", st['card_title']),
        Paragraph("• Cuatro columnas de flujo: <b>Por Iniciar</b>, <b>En Proceso</b>, <b>En Espera</b> y <b>Realizado</b>.", st['bullet_slide']),
        Paragraph("• Tarjetas con código <code>TUB-XXXXX</code>, técnico asignado, sector vecinal y fecha límite de cumplimiento.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Automatizaciones y Sincronización:</b>", st['card_title']),
        Paragraph("• <b>Alerta de Atraso Automática:</b> Si <code>fecha_compromiso < hoy and estado != 'REALIZADO'</code>, el sistema resalta visualmente la tarjeta en rojo y activa indicador de atraso.", st['bullet_slide']),
        Paragraph("• <b>Sincronización Bidireccional Transaccional:</b> Al arrastrar una tarjeta en el Kanban, la entidad <code>Gestion</code> asociada actualiza su estado de inmediato en MySQL (TUB-00507 -> SOC-00514).", st['bullet_slide']),
        Paragraph("• <b>Auditoría de Terreno:</b> Exige adjuntar evidencia fotográfica para pasar a Realizado.", st['bullet_slide']),
    ]

    img_p6 = make_flowable_image(os.path.join(dir_mockups, "Tubo de trabajo (agenda colectiva).png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide6 = Table([[col1, img_p6]], colWidths=[12.6*cm, 12.4*cm])
    t_slide6.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide6)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 7: MÓDULO DE GESTOR SOCIAL: PROTOCOLO MULTI-ETAPA
    # =========================================================================
    story.append(Paragraph("ATENCIÓN SOCIAL Y CASOS DE VULNERABILIDAD", st['cat_slide']))
    story.append(Paragraph("6. Módulo de Gestor Social: Tramitación Multi-Etapa", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Tramitación Rigurosa de Ayudas Sociales:</b>", st['card_title']),
        Paragraph("• Módulo especializado para entrega de subsidios, materiales y apoyos de emergencia a familias vulnerables de la comuna.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Protocolo Multi-Fase Estandarizado:</b>", st['card_title']),
        Paragraph("<b>1. Recepción de Demanda:</b> Ingreso de solicitud vecinal y revisión de puntaje en Registro Social de Hogares (RSH).", st['bullet_slide']),
        Paragraph("<b>2. Visita Domiciliaria:</b> Agendamiento e inspección en terreno del asistente social.", st['bullet_slide']),
        Paragraph("<b>3. Informe Socioeconómico:</b> Justificación técnica y acreditación de necesidad.", st['bullet_slide']),
        Paragraph("<b>4. Dictamen y Entrega:</b> Resolución administrativa con acta de entrega.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Protección de Datos Sensibles:</b> Estricto cumplimiento de la Ley N° 19.628.", st['body_slide']),
    ]

    img_p7 = make_flowable_image(os.path.join(dir_mockups, "Vista funcionario (Gestor Social).png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide7 = Table([[col1, img_p7]], colWidths=[12.6*cm, 12.4*cm])
    t_slide7.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide7)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 8: BASE DE DATOS RELACIONAL Y MODELO MER (3FN)
    # =========================================================================
    story.append(Paragraph("INGENIERÍA DE DATOS Y NORMALIZACIÓN", st['cat_slide']))
    story.append(Paragraph("7. Base de Datos Relacional y Modelo de Datos (MySQL 8.0)", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Estructura y Normalización en 3FN:</b>", st['card_title']),
        Paragraph("• 18 tablas normalizadas en <b>Tercera Forma Normal (3FN)</b>, eliminando anomalías de inserción, actualización y borrado.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Integridad Referencial Estricta:</b>", st['card_title']),
        Paragraph("• Relaciones foráneas maestras protegidas con <code>on_delete=models.PROTECT</code> (impide el borrado accidental de datos históricos en auditorías).", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Optimización de Consultas:</b>", st['card_title']),
        Paragraph("• Índices <code>db_index=True</code> en columnas de alta selectividad: <code>RUT</code>, <code>folio</code>, <code>estado</code> y <code>fecha_registro</code>.", st['bullet_slide']),
        Paragraph("• <b>Prevención de Inconsistencias:</b> El avance de metas no se guarda estático; se calcula en caliente mediante agregaciones del ORM (<code>Count</code>, <code>Sum</code>).", st['bullet_slide']),
    ]

    img_p8 = make_flowable_image(os.path.join(dir_diagrams, "MER.png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide8 = Table([[col1, img_p8]], colWidths=[12.6*cm, 12.4*cm])
    t_slide8.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide8)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 9: REGLAS DE NEGOCIO: ALGORITMO DE METAS Y PONDERACIÓN
    # =========================================================================
    story.append(Paragraph("LÓGICA INSTITUCIONAL Y CÁLCULO DE METAS", st['cat_slide']))
    story.append(Paragraph("8. Reglas de Negocio: Algoritmo de Metas y Semáforo Comunal", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Regla de Oro: Sumatoria de Ponderaciones <= 100%:</b>", st['card_title']),
        Paragraph("• La suma de ponderaciones asignadas a un funcionario debe ser exactamente igual a 100%. Si un supervisor ingresa una asignación con suma acumulada > 100%, el sistema bloquea con <code>ValidationError</code>.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Distinción de Evidencias Probatorias:</b>", st['card_title']),
        Paragraph("• <b>Evidencia Cuantitativa Aprobada:</b> Suma +1 al numerador de la meta cuantitativa.", st['bullet_slide']),
        Paragraph("• <b>Evidencia Cualitativa Aprobada:</b> Respalda el cumplimiento normativo sin distorsionar el cálculo numérico.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Semáforo Comunal Institucional:</b>", st['card_title']),
        Paragraph("• <b>VERDE:</b> Cumplimiento ponderado >= 75%.<br/>• <b>AMARILLO:</b> Cumplimiento entre 50% y 74.9%.<br/>• <b>ROJO:</b> Cumplimiento inferior al 50%.", st['bullet_slide']),
    ]

    data_formulas = [
        [Paragraph("<b>FÓRMULAS MATEMÁTICAS DEL MOTOR DE METAS</b>", st['table_hdr'])],
        [Paragraph("<b>Avance Individual por Meta Cuantitativa:</b><br/><code>Avance_i (%) = min(100, (Evidencias_Aprobadas / Meta_Cuantitativa) * 100)</code>", st['table_cell'])],
        [Paragraph("<b>Cumplimiento Global Ponderado del Funcionario:</b><br/><code>Cumplimiento (%) = Sumatoria(Avance_i * Ponderacion_i / 100)  [Sum P_i = 100%]</code>", st['table_cell'])],
        [Paragraph("<b>Promedio Comunal por Delegación:</b><br/><code>Promedio_Delegacion = (Sumatoria Cumplimientos_Funcionarios) / Total_Funcionarios</code>", st['table_cell'])],
        [Paragraph("<b>Validación en forms.py:</b><br/><code>if total_actual + nueva_ponderacion > 100:<br/>    raise ValidationError('Excede el 100%')</code>", st['code_slide'])],
    ]
    t_formulas = Table(data_formulas, colWidths=[12.0*cm])
    t_formulas.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))

    t_slide9 = Table([[col1, t_formulas]], colWidths=[12.6*cm, 12.4*cm])
    t_slide9.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide9)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 10: SEGURIDAD, CONTROL DE ACCESO (RBAC) Y TOKENS
    # =========================================================================
    story.append(Paragraph("CIBERSEGURIDAD Y CONTROL DE ACCESO", st['cat_slide']))
    story.append(Paragraph("9. Seguridad, Control de Acceso (RBAC) y Tokens Criptográficos", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Modelo de Seguridad Basado en Roles (RBAC):</b>", st['card_title']),
        Paragraph("• <b>Administrador:</b> Control comunal total, gestión de usuarios, roles y mantenedores.", st['bullet_slide']),
        Paragraph("• <b>Supervisor:</b> Dictamen de evidencias y monitoreo de su delegación asignada.", st['bullet_slide']),
        Paragraph("• <b>Funcionario:</b> Captura de atenciones, operación de tareas y consulta exclusiva de sus metas.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Aislamiento Territorial Multi-Tenant:</b>", st['card_title']),
        Paragraph("• <code>context_processors.py</code> filtra en cada petición los QuerySets según la delegación de la sesión activa.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Recuperación Criptográfica por Token (Requisito Eva 3):</b>", st['card_title']),
        Paragraph("• Enlaces con <code>PasswordResetTokenGenerator</code>: token firmado que codifica UID y hash de clave; expira a las 24 horas y se invalida inmediatamente tras el primer uso.", st['bullet_slide']),
    ]

    data_sec = [
        [Paragraph("Capa de Seguridad", st['table_hdr']), Paragraph("Mecanismo / Implementación", st['table_hdr'])],
        [Paragraph("Hashing Claves", st['table_cell_bold']), Paragraph("PBKDF2 SHA-256 con 600.000 iteraciones y salt único.", st['table_cell'])],
        [Paragraph("Protección CSRF", st['table_cell_bold']), Paragraph("Tokens criptográficos obligatorios en peticiones POST.", st['table_cell'])],
        [Paragraph("Prevención SQLi", st['table_cell_bold']), Paragraph("Consultas 100% parametrizadas mediante el ORM de Django.", st['table_cell'])],
        [Paragraph("Prevención XSS", st['table_cell_bold']), Paragraph("Autoescape automático en motor de plantillas DTL.", st['table_cell'])],
        [Paragraph("Protección Evidencias", st['table_cell_bold']), Paragraph("Nombres sanitizados con UUID4 y validación MIME.", st['table_cell'])],
        [Paragraph("Sesiones Seguras", st['table_cell_bold']), Paragraph("Cookies HTTPOnly, SameSite='Lax' y timeout por inactividad.", st['table_cell'])],
    ]
    t_sec = Table(data_sec, colWidths=[4.2*cm, 7.8*cm])
    t_sec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))

    t_slide10 = Table([[col1, t_sec]], colWidths=[12.6*cm, 12.4*cm])
    t_slide10.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide10)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 11: DESPLIEGUE EN PRODUCCIÓN EN LA NUBE DE AWS
    # =========================================================================
    story.append(Paragraph("ARQUITECTURA CLOUD Y ENTORNO PRODUCTIVO", st['cat_slide']))
    story.append(Paragraph("10. Despliegue en Producción en la Nube de AWS (EC2)", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Despliegue Operativo en AWS EC2 (Condición de Entrega):</b>", st['card_title']),
        Paragraph("• <b>Instancia:</b> Ubuntu Server 22.04 LTS en AWS Región <code>us-east-1</code>.", st['bullet_slide']),
        Paragraph("• <b>IP Elástica Pública:</b> <code>http://3.213.246.194:8000/</code>", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Pila de Producción de Alto Rendimiento:</b>", st['card_title']),
        Paragraph("• <b>Nginx (Reverse Proxy):</b> Escucha en puerto 8000; sirve directamente archivos estáticos y media con compresión Gzip.", st['bullet_slide']),
        Paragraph("• <b>Gunicorn (WSGI Server):</b> Demonio gestionado por <code>systemd</code> (<code>sgr.service</code>) con workers asíncronos y reinicio automático.", st['bullet_slide']),
        Paragraph("• <b>MySQL Server 8.0:</b> Base de datos relacional local asegurada con socket UNIX privado.", st['bullet_slide']),
        Paragraph("• <b>Seguridad Cloud:</b> Variables en <code>.env</code> fuera de Git; <code>DEBUG=False</code>.", st['bullet_slide']),
    ]

    data_cloud = [
        [Paragraph("Componente Cloud", st['table_hdr']), Paragraph("Configuración en Servidor AWS", st['table_hdr'])],
        [Paragraph("Instancia EC2", st['table_cell_bold']), Paragraph("t3.small / Ubuntu 22.04 LTS (3.213.246.194)", st['table_cell'])],
        [Paragraph("Servidor Web", st['table_cell_bold']), Paragraph("Nginx 1.18 Reverse Proxy + Static Cache", st['table_cell'])],
        [Paragraph("Servidor WSGI", st['table_cell_bold']), Paragraph("Gunicorn 21.2 (3 Workers systemd service)", st['table_cell'])],
        [Paragraph("Base de Datos", st['table_cell_bold']), Paragraph("MySQL Server 8.0 (UTF-8 MB4, InnoDB Engine)", st['table_cell'])],
        [Paragraph("Swagger UI", st['table_cell_bold']), Paragraph("http://3.213.246.194:8000/api/swagger/", st['table_cell'])],
        [Paragraph("phpMyAdmin", st['table_cell_bold']), Paragraph("http://3.213.246.194:8000/phpmyadmin/", st['table_cell'])],
    ]
    t_cloud = Table(data_cloud, colWidths=[4.2*cm, 7.8*cm])
    t_cloud.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))

    t_slide11 = Table([[col1, t_cloud]], colWidths=[12.6*cm, 12.4*cm])
    t_slide11.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide11)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 12: TRABAJO COLABORATIVO Y METODOLOGÍA ÁGIL
    # =========================================================================
    story.append(Paragraph("METODOLOGÍA DE TRABAJO Y COLABORACIÓN", st['cat_slide']))
    story.append(Paragraph("11. Trabajo Colaborativo y Metodología Ágil (Scrum & GitFlow)", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Metodología Ágil Scrum:</b>", st['card_title']),
        Paragraph("• Sprints semanales con ceremonias diarias de sincronización y revisiones continuas.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Control de Versiones y GitFlow:</b>", st['card_title']),
        Paragraph("• Repositorio central: <code>github.com/iScreamyy6/Backend</code>.", st['bullet_slide']),
        Paragraph("• Rama <code>main</code> protegida para producción; ramas <code>feature/*</code> para módulos aislados.", st['bullet_slide']),
        Paragraph("• Disciplina estricta de commits semánticos en español documentando causa y solución.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Estándares de Calidad:</b> Cumplimiento riguroso de la guía de estilo PEP 8 y pruebas automatizadas como control de calidad previo a cada fusión.", st['body_slide']),
    ]

    data_roles = [
        [Paragraph("Integrante del Equipo", st['table_hdr']), Paragraph("Rol Scrum", st['table_hdr']), Paragraph("Responsabilidad Principal", st['table_hdr'])],
        [Paragraph("Emanuel Román Serón", st['table_cell_bold']), Paragraph("Scrum Master & Cloud Arch.", st['table_cell']), Paragraph("Arquitectura backend, seguridad RBAC, API REST, despliegue AWS y testing automatizado.", st['table_cell'])],
        [Paragraph("Benjamín Antipa", st['table_cell_bold']), Paragraph("Dev Team (Frontend & UX)", st['table_cell']), Paragraph("Maquetación Bootstrap 5, Tablero Kanban, diseño responsivo y validaciones cliente.", st['table_cell'])],
        [Paragraph("Álvaro Obregón", st['table_cell_bold']), Paragraph("Dev Team (Data & Quality)", st['table_cell']), Paragraph("Lógica de metas, bandeja de evidencias, modelos 3FN y control de calidad.", st['table_cell'])],
    ]
    t_roles = Table(data_roles, colWidths=[3.8*cm, 3.2*cm, 5.0*cm])
    t_roles.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F8FAFC")]),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))

    t_slide12 = Table([[col1, t_roles]], colWidths=[12.6*cm, 12.4*cm])
    t_slide12.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide12)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 13: PROTOCOLO DE PRUEBAS AUTOMATIZADAS Y RESOLUCIÓN
    # =========================================================================
    story.append(Paragraph("ASEGURAMIENTO DE CALIDAD Y TESTING", st['cat_slide']))
    story.append(Paragraph("12. Protocolo de Pruebas Automatizadas y Resolución de Fallos", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Certificación de la Suite Automatizada (<code>test_suite.py</code>):</b>", st['card_title']),
        Paragraph("• 12 casos de prueba críticos ejecutados de punta a punta (autenticación, mantenedores, RUT, Kanban, metas, token seguro, dictamen y aislamiento territorial).", st['bullet_slide']),
        Paragraph("• <b>Resultado:</b> 100% de casos aprobados (0 fallos en producción).", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Discrepancias Reales Documentadas y Resueltas:</b>", st['card_title']),
        Paragraph("• <b>Caso 1:</b> <code>NameError: name 'Funcionario' is not defined</code> en <code>context_processors.py</code> (L95). <i>Solución:</i> Se importó el modelo en la cabecera. Repetición: 100% OK.", st['bullet_slide']),
        Paragraph("• <b>Caso 2:</b> Desincronización Kanban-Gestiones. <i>Solución:</i> Actualización transaccional bidireccional inmediata.", st['bullet_slide']),
        Paragraph("• <b>Caso 3:</b> Intento de ponderación >100%. <i>Solución:</i> Validación <code>clean()</code> estricta.", st['bullet_slide']),
    ]

    data_log = [
        [Paragraph("<b>EVIDENCIA DE SALIDA DE PRUEBAS AUTOMATIZADAS</b>", st['table_hdr'])],
        [Paragraph("<code>[OK] Home, Login y Mantenedores OK<br/>[OK] CRUD Vecinos (99.999.999-9) y Territorios OK<br/>[OK] Validación 1: Bloqueo de sumatoria ponderación > 100%<br/>[OK] Validación 2: Exigencia estricta de meta cuantitativa > 0<br/>[OK] Semáforo Comunal y Valor por Gestión (+0.5%) OK<br/>[OK] Folio ATC-00117 y derivación a Tubo TUB-00505 OK<br/>[OK] Sincronización Kanban: TUB-00507 -> SOC-00514 OK<br/>[OK] Token criptográfico generado, validado y consumido OK<br/>[OK] Bandeja de Evidencias: Aprobación incrementa meta 0 -> 1<br/>[OK] Limpieza total: 0 residuos en base de datos<br/>[EXITO COMPLETO EVALUACIÓN #3] 100% FUNCIONAL</code>", st['code_slide'])],
    ]
    t_log = Table(data_log, colWidths=[12.0*cm])
    t_log.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#0F5132")),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))

    t_slide13 = Table([[col1, t_log]], colWidths=[12.6*cm, 12.4*cm])
    t_slide13.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide13)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 14: CUADRO DE MANDO EJECUTIVO Y SEMÁFORO COMUNAL
    # =========================================================================
    story.append(Paragraph("BUSINESS INTELLIGENCE Y MONITOREO EN TIEMPO REAL", st['cat_slide']))
    story.append(Paragraph("13. Cuadro de Mando Ejecutivo y Semáforo Comunal", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Control Estratégico en Tiempo Real:</b>", st['card_title']),
        Paragraph("• Cuadro de mando que consolida el desempeño territorial de las 6 delegaciones de La Serena.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Indicadores Principales en Pantalla:</b>", st['card_title']),
        Paragraph("• <b>Semáforo Comunal:</b> Estado de avance consolidado con ponderación automática.", st['bullet_slide']),
        Paragraph("• <b>Carga de Atenciones:</b> Distribución por tipo de requerimiento y Junta de Vecinos.", st['bullet_slide']),
        Paragraph("• <b>Trazabilidad del Tubo:</b> Compromisos en curso y detección de alertas de atraso.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Preparación para la Demostración en Vivo:</b>", st['card_title']),
        Paragraph("• El sistema se encuentra 100% operativo en AWS (<code>http://3.213.246.194:8000/</code>), preparado para la sesión de demostración interactiva con la docente posterior a la exposición.", st['body_slide']),
    ]

    img_p14 = make_flowable_image(os.path.join(dir_mockups, "Semáforo.png"), max_w=12.2*cm, max_h=13.0*cm)
    t_slide14 = Table([[col1, img_p14]], colWidths=[12.6*cm, 12.4*cm])
    t_slide14.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide14)
    story.append(PageBreak())

    # =========================================================================
    # DIAPOSITIVA 15: CONCLUSIONES, MEJORA CONTINUA Y CIERRE
    # =========================================================================
    story.append(Paragraph("EVALUACIÓN FINAL Y HOJA DE RUTA", st['cat_slide']))
    story.append(Paragraph("14. Conclusiones, Mejora Continua y Ronda de Preguntas", st['title_slide']))
    story.append(Spacer(1, 0.2 * cm))

    col1 = [
        Paragraph("<b>Grado de Cumplimiento de Objetivos:</b>", st['card_title']),
        Paragraph("• <b>100% de Cumplimiento:</b> Requerimientos de negocio, técnicos y pedagógicos satisfechos en su totalidad.", st['bullet_slide']),
        Paragraph("• <b>Transformación Municipal Real:</b> Reemplazo de cuadernos y planillas aisladas por una plataforma auditable y segura.", st['bullet_slide']),
        Paragraph("• <b>Despliegue Certificado:</b> Sistema operativo en AWS bajo estándares de gobierno digital.", st['bullet_slide']),
        Spacer(1, 0.15 * cm),
        Paragraph("<b>Hoja de Ruta (Mejora Continua Priorizada):</b>", st['card_title']),
        Paragraph("• <b>P1 (Alta):</b> Caché en memoria con Redis para cálculo instantáneo del Semáforo.", st['bullet_slide']),
        Paragraph("• <b>P2 (Media):</b> Notificaciones push y WhatsApp a vecinos sobre el estado de sus solicitudes.", st['bullet_slide']),
        Paragraph("• <b>P3 (Media):</b> Firma electrónica avanzada en dictámenes del Gestor Social.", st['bullet_slide']),
        Paragraph("• <b>P4 (Baja):</b> Aplicación móvil PWA offline para cuadrillas rurales cordilleranas.", st['bullet_slide']),
    ]

    data_cierre = [
        [Paragraph("<b>¡MUCHAS GRACIAS POR SU ATENCIÓN!</b>", st['table_hdr'])],
        [Paragraph("<b>SISTEMA DE GESTIÓN DE RESULTADOS (SGR)</b><br/>Ilustre Municipalidad de La Serena<br/><br/><b>Equipo Expositor:</b><br/>• Emanuel Román Serón<br/>• Benjamín Antipa<br/>• Álvaro Obregón<br/><br/><i>Quedamos a su entera disposición para responder las preguntas individuales y realizar la demostración funcional en AWS.</i>", st['table_cell'])],
    ]
    t_cierre = Table(data_cierre, colWidths=[12.0*cm])
    t_cierre.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#1E3A8A")),
        ('BACKGROUND', (0,1), (-1,-1), colors.HexColor("#F8FAFC")),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#CBD5E1")),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))

    t_slide15 = Table([[col1, t_cierre]], colWidths=[12.6*cm, 12.4*cm])
    t_slide15.setStyle(TableStyle([('VALIGN', (0,0), (-1,-1), 'TOP'), ('LEFTPADDING', (0,0), (-1,-1), 0), ('RIGHTPADDING', (0,0), (-1,-1), 0)]))
    story.append(t_slide15)

    doc.build(story, canvasmaker=LandscapeSlideCanvas)
    print(f"Presentacion horizontal generada exitosamente en: {output_pdf_path}")


if __name__ == '__main__':
    build_landscape_presentation()
