"""
Script especializado para generar el NUEVO MODELO ENTIDAD-RELACIÓN (MER) COMPLETO Y ACTUALIZADO
del Sistema de Gestión de Resultados (SGR), incorporando las 20 tablas reales del sistema:
- Territorios y Juntas de Vecinos
- Padrón de Vecinos y Participación Comunitaria
- Roles, Usuarios y Perfiles con Delegaciones Autorizadas
- Tipos de Atención, Subatenciones y Atenciones Ciudadanas (Folios ATC)
- Gestiones Centralizadas, Tubo de Trabajo (Kanban) y Gestor Social
- Evidencias Probatorias con Dictamen
- Metas Trimestrales, Asignaciones Ponderadas y Semáforo Comunal
"""

import os
import sys
import time

def generar_html_mer():
    html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Nuevo MER Completo SGR - I. Municipalidad de La Serena</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background-color: #0F172A;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    color: #F8FAFC;
    padding: 30px;
    width: 2550px;
    height: 1750px;
    position: relative;
  }
  
  /* Cabecera Principal */
  .diagram-header {
    background: linear-gradient(135deg, #1E3A8A 0%, #0F172A 100%);
    border: 2px solid #3B82F6;
    border-radius: 12px;
    padding: 16px 28px;
    margin-bottom: 25px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 10px 25px -5px rgba(0,0,0,0.5);
  }
  .diagram-title {
    font-size: 26px;
    font-weight: 800;
    letter-spacing: -0.5px;
    color: #FFFFFF;
  }
  .diagram-subtitle {
    font-size: 13px;
    color: #94A3B8;
    margin-top: 4px;
  }
  .badges-container {
    display: flex;
    gap: 12px;
  }
  .badge {
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .badge-blue { background: #1E40AF; color: #DBEAFE; border: 1px solid #3B82F6; }
  .badge-green { background: #065F46; color: #D1FAE5; border: 1px solid #10B981; }
  .badge-amber { background: #92400E; color: #FEF3C7; border: 1px solid #F59E0B; }
  .badge-purple { background: #581C87; color: #F3E8FF; border: 1px solid #A855F7; }

  /* Tablas / Entidades */
  .table-card {
    position: absolute;
    background: #1E293B;
    border-radius: 8px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.4);
    overflow: hidden;
    font-size: 11px;
    border: 1.5px solid #334155;
    z-index: 10;
  }
  .table-header {
    padding: 8px 12px;
    font-weight: 700;
    font-size: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #FFFFFF;
  }
  .th-blue   { background: #1E3A8A; border-bottom: 2px solid #3B82F6; }
  .th-green  { background: #065F46; border-bottom: 2px solid #10B981; }
  .th-amber  { background: #92400E; border-bottom: 2px solid #F59E0B; }
  .th-purple { background: #581C87; border-bottom: 2px solid #A855F7; }
  .th-slate  { background: #334155; border-bottom: 2px solid #64748B; }

  .table-body {
    padding: 4px 0;
    background: #1E293B;
  }
  .table-row {
    display: flex;
    justify-content: space-between;
    padding: 3.5px 10px;
    border-bottom: 1px solid #283548;
  }
  .table-row:last-child { border-bottom: none; }
  .table-row:hover { background: #283548; }

  .col-name {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 11px;
    color: #E2E8F0;
    display: flex;
    align-items: center;
    gap: 5px;
  }
  .col-type {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 10px;
    color: #94A3B8;
  }
  
  .pk-tag {
    background: #EAB308;
    color: #713F12;
    font-size: 8.5px;
    font-weight: 800;
    padding: 1px 4px;
    border-radius: 3px;
    line-height: 1;
  }
  .fk-tag {
    background: #3B82F6;
    color: #EFF6FF;
    font-size: 8.5px;
    font-weight: 800;
    padding: 1px 4px;
    border-radius: 3px;
    line-height: 1;
  }

  /* Capa SVG de lineas de conexion */
  svg.connectors {
    position: absolute;
    top: 0;
    left: 0;
    width: 2550px;
    height: 1750px;
    pointer-events: none;
    z-index: 5;
  }
  .rel-line {
    fill: none;
    stroke-width: 1.8;
    opacity: 0.65;
  }
  .line-blue   { stroke: #60A5FA; }
  .line-green  { stroke: #34D399; }
  .line-amber  { stroke: #FBBF24; }
  .line-purple { stroke: #C084FC; }
  .line-slate  { stroke: #94A3B8; }
</style>
</head>
<body>

<!-- Cabecera Oficial del Diagrama -->
<div class="diagram-header">
  <div>
    <div class="diagram-title">MODELO ENTIDAD-RELACIÓN (MER) ACTUALIZADO — SISTEMA SGR</div>
    <div class="diagram-subtitle">Ilustre Municipalidad de La Serena | Proyecto Integrado — Base de Datos Normalizada en Tercera Forma Normal (3FN) con 20 Tablas Relacionales</div>
  </div>
  <div class="badges-container">
    <div class="badge badge-blue">Organización & Territorio</div>
    <div class="badge badge-green">Atenciones & Operaciones</div>
    <div class="badge badge-amber">Acción Social</div>
    <div class="badge badge-purple">Metas & Semáforo</div>
    <div class="badge badge-slate">Seguridad & RBAC</div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- CAPA SVG DE RELACIONES Y CONEXIONES (Cardinales 1:N y 1:1) -->
<!-- ========================================================================= -->
<svg class="connectors">
  <defs>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#60A5FA"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#34D399"/>
    </marker>
    <marker id="arrow-amber" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#FBBF24"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#C084FC"/>
    </marker>
  </defs>

  <!-- delegaciones -> territorios (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 450 200 L 330 200 L 330 250 L 300 250" />
  
  <!-- territorios -> juntas_vecinos (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 175 420 L 175 480" />

  <!-- juntas_vecinos -> participaciones_juntas (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 175 700 L 175 760" />

  <!-- vecinos -> participaciones_juntas (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 420 830 L 320 830" />

  <!-- delegaciones -> funcionarios (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 720 180 L 800 180 L 800 260" />

  <!-- auth_user -> perfiles_usuarios (1:1) -->
  <path class="rel-line line-slate" marker-end="url(#arrow-blue)" d="M 940 160 L 940 200 L 1150 200 L 1150 260" />

  <!-- roles -> perfiles_usuarios (1:N) -->
  <path class="rel-line line-slate" marker-end="url(#arrow-blue)" d="M 1250 180 L 1250 260" />

  <!-- tipos_atencion -> sub_atenciones (1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 1600 200 L 1600 260" />

  <!-- tipos_atencion -> atenciones_ciudadanas (1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 1720 180 L 1760 180 L 1760 520 L 1720 520" />

  <!-- sub_atenciones -> atenciones_ciudadanas (1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 1600 420 L 1600 480" />

  <!-- vecinos -> atenciones_ciudadanas (1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 680 810 L 1400 810 L 1400 620 L 1440 620" />

  <!-- delegaciones -> atenciones_ciudadanas (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 720 220 L 1420 220 L 1420 560 L 1440 560" />

  <!-- atenciones_ciudadanas -> actividades (1:1 o 1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 1440 700 L 1130 700 L 1130 730" />

  <!-- funcionarios -> actividades (1:N) -->
  <path class="rel-line line-blue" marker-end="url(#arrow-blue)" d="M 920 440 L 920 620" />

  <!-- actividades -> evidencias (1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 800 1250 L 800 1320 L 580 1320 L 580 1350" />

  <!-- actividades -> compromisos_tubo (1:1 o 1:N) -->
  <path class="rel-line line-green" marker-end="url(#arrow-green)" d="M 950 1250 L 950 1350" />

  <!-- actividades -> gestiones_sociales (1:1) -->
  <path class="rel-line line-amber" marker-end="url(#arrow-amber)" d="M 1100 1250 L 1100 1320 L 1320 1320 L 1320 1350" />

  <!-- periodos_evaluacion -> metas_funcionario (1:N) -->
  <path class="rel-line line-purple" marker-end="url(#arrow-purple)" d="M 1980 680 L 1980 750 L 1850 750 L 1850 820" />

  <!-- items_metas -> metas_funcionario (1:N) -->
  <path class="rel-line line-purple" marker-end="url(#arrow-purple)" d="M 1980 430 L 1980 480 L 1890 480 L 1890 820" />

  <!-- funcionarios -> metas_funcionario (1:N) -->
  <path class="rel-line line-purple" marker-end="url(#arrow-purple)" d="M 1050 350 L 1750 350 L 1750 820" />

  <!-- periodos_evaluacion -> indicadores_delegacion (1:N) -->
  <path class="rel-line line-purple" marker-end="url(#arrow-purple)" d="M 2120 680 L 2120 820" />

  <!-- delegaciones -> indicadores_delegacion (1:N) -->
  <path class="rel-line line-purple" marker-end="url(#arrow-purple)" d="M 720 120 L 2250 120 L 2250 820" />
</svg>

<!-- ========================================================================= -->
<!-- 1. ZONA ORGANIZACIÓN Y TERRITORIO -->
<!-- ========================================================================= -->

<!-- delegaciones -->
<div class="table-card" style="left: 450px; top: 100px; width: 270px;">
  <div class="table-header th-blue"><span>🏛️ delegaciones</span><span class="badge" style="background:#2563EB;">Master</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_delegacion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">direccion</span><span class="col-type">VARCHAR(200)</span></div>
    <div class="table-row"><span class="col-name">comuna</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">ambito</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">responsable</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">fecha_creacion</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- territorios -->
<div class="table-card" style="left: 50px; top: 220px; width: 250px;">
  <div class="table-header th-blue"><span>📍 territorios</span><span class="badge" style="background:#1D4ED8;">Territorio</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_territorio</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> delegacion_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">descripcion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- juntas_vecinos -->
<div class="table-card" style="left: 50px; top: 480px; width: 250px;">
  <div class="table-header th-blue"><span>🏡 juntas_vecinos</span><span class="badge" style="background:#1E40AF;">JJVV</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_junta</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> delegacion_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> territorio_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">direccion</span><span class="col-type">VARCHAR(200)</span></div>
    <div class="table-row"><span class="col-name">fecha_constitucion</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- participaciones_juntas -->
<div class="table-card" style="left: 50px; top: 760px; width: 270px;">
  <div class="table-header th-blue"><span>👥 participaciones_juntas</span><span class="badge" style="background:#1E3A8A;">Directiva</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_participacion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> vecino_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> junta_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">es_dirigente</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">cargo</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">fecha_incorporacion</span><span class="col-type">DATE</span></div>
  </div>
</div>

<!-- vecinos (Padrón Ciudadano) -->
<div class="table-card" style="left: 420px; top: 740px; width: 260px;">
  <div class="table-header th-blue"><span>👤 vecinos (Padrón)</span><span class="badge" style="background:#2563EB;">Ciudadano</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_vecino</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">rut (Módulo 11)</span><span class="col-type">VARCHAR(12) UNIQUE</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">telefono</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">correo</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">direccion</span><span class="col-type">VARCHAR(200)</span></div>
    <div class="table-row"><span class="col-name">territorio</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- 2. ZONA SEGURIDAD Y RECURSOS HUMANOS -->
<!-- ========================================================================= -->

<!-- auth_user -->
<div class="table-card" style="left: 800px; top: 50px; width: 240px;">
  <div class="table-header th-slate"><span>🔐 auth_user</span><span class="badge" style="background:#475569;">Auth</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">username</span><span class="col-type">VARCHAR(150) UNIQUE</span></div>
    <div class="table-row"><span class="col-name">password (PBKDF2)</span><span class="col-type">VARCHAR(128)</span></div>
    <div class="table-row"><span class="col-name">email</span><span class="col-type">VARCHAR(254)</span></div>
    <div class="table-row"><span class="col-name">is_superuser</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">is_active</span><span class="col-type">BOOLEAN</span></div>
  </div>
</div>

<!-- roles -->
<div class="table-card" style="left: 1100px; top: 50px; width: 240px;">
  <div class="table-header th-slate"><span>🛡️ roles</span><span class="badge" style="background:#475569;">RBAC</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_rol</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">alcance_autorizado</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">permisos</span><span class="col-type">VARCHAR(100)</span></div>
  </div>
</div>

<!-- perfiles_usuarios -->
<div class="table-card" style="left: 1100px; top: 260px; width: 270px;">
  <div class="table-header th-slate"><span>🔑 perfiles_usuarios</span><span class="badge" style="background:#334155;">Perfil</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id</span><span class="col-type">BIGINT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> user_id</span><span class="col-type">INT (1:1)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> rol_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> delegacion_activa</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">telefono</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">codigo_recuperacion</span><span class="col-type">VARCHAR(6)</span></div>
    <div class="table-row"><span class="col-name">codigo_expiracion</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- funcionarios -->
<div class="table-card" style="left: 780px; top: 260px; width: 270px;">
  <div class="table-header th-slate"><span>👔 funcionarios</span><span class="badge" style="background:#334155;">RRHH</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_funcionario</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> user_id</span><span class="col-type">INT (1:1)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">cargo</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">activo</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">fecha_ingreso</span><span class="col-type">DATE</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- 3. ZONA CATÁLOGOS Y ATENCIÓN CIUDADANA -->
<!-- ========================================================================= -->

<!-- tipos_atencion -->
<div class="table-card" style="left: 1450px; top: 80px; width: 240px;">
  <div class="table-header th-green"><span>📋 tipos_atencion</span><span class="badge" style="background:#059669;">Catálogo</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_tipo</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">descripcion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- sub_atenciones -->
<div class="table-card" style="left: 1450px; top: 260px; width: 240px;">
  <div class="table-header th-green"><span>📑 sub_atenciones</span><span class="badge" style="background:#059669;">Cascada</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_subatencion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- atenciones_ciudadanas -->
<div class="table-card" style="left: 1440px; top: 480px; width: 280px;">
  <div class="table-header th-green"><span>🎫 atenciones_ciudadanas</span><span class="badge" style="background:#10B981;">Ventanilla</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_atencion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">folio</span><span class="col-type">VARCHAR(20) UNIQUE</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_vecino</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">solicitante</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">rut_solicitante</span><span class="col-type">VARCHAR(12)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_usuario_resp</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">descripcion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- 4. ZONA OPERATIVA Y NÚCLEO CENTRAL (ACTIVIDADES, EVIDENCIAS, KANBAN, SOCIAL) -->
<!-- ========================================================================= -->

<!-- actividades (Gestión Central) -->
<div class="table-card" style="left: 760px; top: 620px; width: 330px; border: 2px solid #10B981;">
  <div class="table-header th-green"><span>🎯 actividades (Gestión Núcleo)</span><span class="badge" style="background:#047857;">Central</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_actividad</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(30) UNIQUE</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_vecino</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_compromiso</span><span class="col-type">INT (Tubo)</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_atencion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_gestion_social</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">solicitud</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">accion</span><span class="col-type">VARCHAR(255)</span></div>
    <div class="table-row"><span class="col-name">responsable</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">codigo_evidencia</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">estado_evidencia</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">tipo_impacto</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- evidencias -->
<div class="table-card" style="left: 450px; top: 1350px; width: 270px;">
  <div class="table-header th-green"><span>📷 evidencias</span><span class="badge" style="background:#059669;">Dictamen</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_evidencia</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_actividad</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">archivo_ruta / imagen</span><span class="col-type">FILE</span></div>
    <div class="table-row"><span class="col-name">verificador_valido</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">tipo_impacto</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">estado_validacion</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">observacion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">fecha_revision</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- compromisos_tubo (Kanban) -->
<div class="table-card" style="left: 770px; top: 1350px; width: 290px;">
  <div class="table-header th-green"><span>📌 compromisos_tubo (Kanban)</span><span class="badge" style="background:#047857;">Tubo</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_compromiso</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20) UNIQUE</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_responsable</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_actividad</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">actividad</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">territorio</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">fecha_compromiso</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">unidad</span><span class="col-type">INT</span></div>
  </div>
</div>

<!-- gestiones_sociales -->
<div class="table-card" style="left: 1110px; top: 1350px; width: 290px;">
  <div class="table-header th-amber"><span>🤝 gestiones_sociales</span><span class="badge" style="background:#D97706;">Social</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_gestion_social</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20) UNIQUE</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">rut / usuario</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">requiere_visita</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">primera_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">segunda_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">fecha_entrega_informe</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">tercera_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(30)</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- 5. ZONA METAS, EVALUACIÓN Y SEMÁFORO COMUNAL -->
<!-- ========================================================================= -->

<!-- items_metas -->
<div class="table-card" style="left: 1850px; top: 220px; width: 260px;">
  <div class="table-header th-purple"><span>🎯 items_metas</span><span class="badge" style="background:#7C3AED;">Catálogo</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_item</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">tipo_meta</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">ponderacion</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- periodos_evaluacion -->
<div class="table-card" style="left: 1850px; top: 480px; width: 260px;">
  <div class="table-header th-purple"><span>📅 periodos_evaluacion</span><span class="badge" style="background:#9333EA;">Trimestre</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_periodo</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">fecha_inicio</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">fecha_cierre</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">dias_totales</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">activo</span><span class="col-type">BOOLEAN</span></div>
  </div>
</div>

<!-- metas_funcionario -->
<div class="table-card" style="left: 1550px; top: 820px; width: 300px; border: 2px solid #A855F7;">
  <div class="table-header th-purple"><span>📊 metas_funcionario</span><span class="badge" style="background:#7E22CE;">Ponderación</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_meta</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_periodo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">item</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">ponderador (&le; 100%)</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">meta_periodo (> 0)</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">avance_actual</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">porcentaje_cumplimiento</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">cumplimiento_ponderado</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">felicitaciones / reclamos</span><span class="col-type">INT</span></div>
  </div>
</div>

<!-- indicadores_delegacion -->
<div class="table-card" style="left: 1950px; top: 820px; width: 280px;">
  <div class="table-header th-purple"><span>🚦 indicadores_delegacion</span><span class="badge" style="background:#581C87;">Semáforo</span></div>
  <div class="table-body">
    <div class="table-row"><span class="col-name"><span class="pk-tag">PK</span> id_indicador</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name"><span class="fk-tag">FK</span> id_periodo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">area</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">responsable</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">avance_porcentaje</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">estado_semaforo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">licencias / vacaciones</span><span class="col-type">INT</span></div>
  </div>
</div>

</body>
</html>
"""
    html_path = os.path.abspath(os.path.join(
        os.path.dirname(__file__), "Contexto de la problematica", "02_Modelamiento_y_Diseno", "Diagramas", "modelo_mer_actualizado.html"
    ))
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    return html_path

def renderizar_mer_png():
    html_path = generar_html_mer()
    diagrams_dir = os.path.dirname(html_path)
    png_path = os.path.join(diagrams_dir, "MER.png")
    png_backup = os.path.join(diagrams_dir, "MER_antiguo_8_tablas.png")

    # Si existe el MER antiguo y no tiene backup, respaldarlo
    if os.path.exists(png_path) and not os.path.exists(png_backup):
        import shutil
        shutil.copyfile(png_path, png_backup)
        print(f"Respaldo del MER antiguo guardado en: {png_backup}")

    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    chrome_opts = Options()
    chrome_opts.add_argument("--headless=new")
    chrome_opts.add_argument("--window-size=2600,1800")
    chrome_opts.add_argument("--disable-gpu")
    chrome_opts.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=chrome_opts)
    try:
        url = f"file:///{html_path.replace(os.sep, '/')}"
        print(f"Cargando diagrama en Chrome: {url}")
        driver.get(url)
        time.sleep(2)
        driver.save_screenshot(png_path)
        print(f"¡NUEVO MER.png generado exitosamente en: {png_path}!")
    finally:
        driver.quit()

if __name__ == '__main__':
    renderizar_mer_png()
