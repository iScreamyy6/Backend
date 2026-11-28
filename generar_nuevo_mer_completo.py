"""
Script automatizado de alta precision para generar el nuevo Modelo Entidad-Relacion (MER)
del Sistema de Gestion de Resultados (SGR) para la I. Municipalidad de La Serena.
- 20 Tablas Relacionales completas
- Diseno profesional Enterprise Light (estilo dbdiagram.io / MySQL Workbench)
- Posicionamiento en 5 columnas logicas sin solapamiento
- Enrutamiento automatico y matematicamente exacto de lineas mediante JavaScript
"""

import os
import sys
import time

def generar_html_mer():
    html_content = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Modelo Entidad-Relación Oficial SGR - Ilustre Municipalidad de La Serena</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background-color: #F8FAFC;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    color: #0F172A;
    padding: 25px 35px;
    width: 2350px;
    height: 1850px;
    position: relative;
  }
  
  /* Banner Superior */
  .diagram-header {
    background: #FFFFFF;
    border: 1.5px solid #CBD5E1;
    border-left: 6px solid #1E3A8A;
    border-radius: 8px;
    padding: 14px 24px;
    margin-bottom: 25px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
  }
  .diagram-title {
    font-size: 22px;
    font-weight: 800;
    color: #1E3A8A;
    letter-spacing: -0.3px;
  }
  .diagram-subtitle {
    font-size: 12px;
    color: #64748B;
    margin-top: 3px;
  }
  .legend-container {
    display: flex;
    gap: 12px;
  }
  .legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 4px;
    border: 1px solid #E2E8F0;
    background: #F1F5F9;
  }
  .dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
  .dot-blue   { background: #1E3A8A; }
  .dot-indigo { background: #4338CA; }
  .dot-teal   { background: #0D9488; }
  .dot-green  { background: #15803D; }
  .dot-purple { background: #7E22CE; }

  /* Tarjetas de Tablas */
  .table-card {
    position: absolute;
    background: #FFFFFF;
    border-radius: 6px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
    overflow: hidden;
    font-size: 10.5px;
    border: 1px solid #CBD5E1;
    z-index: 10;
  }
  .table-header {
    padding: 6px 10px;
    font-weight: 700;
    font-size: 11.5px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: #FFFFFF;
  }
  .th-blue   { background: #1E3A8A; }
  .th-indigo { background: #4338CA; }
  .th-teal   { background: #0D9488; }
  .th-green  { background: #15803D; }
  .th-purple { background: #7E22CE; }
  .th-slate  { background: #334155; }

  .table-tag {
    font-size: 9px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 3px;
    background: rgba(255,255,255,0.25);
    text-transform: uppercase;
  }

  .table-body {
    padding: 3px 0;
    background: #FFFFFF;
  }
  .table-row {
    display: flex;
    justify-content: space-between;
    padding: 2.8px 8px;
    border-bottom: 1px solid #F1F5F9;
  }
  .table-row:last-child { border-bottom: none; }
  .table-row.row-pk { background: #FEFCE8; }
  .table-row.row-fk { background: #F8FAFC; }

  .col-name {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 10.5px;
    color: #0F172A;
    display: flex;
    align-items: center;
    gap: 4px;
  }
  .col-type {
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 9.5px;
    color: #64748B;
  }
  
  .pk-tag {
    background: #CA8A04;
    color: #FFFFFF;
    font-size: 8px;
    font-weight: 800;
    padding: 1px 3px;
    border-radius: 2px;
  }
  .fk-tag {
    background: #2563EB;
    color: #FFFFFF;
    font-size: 8px;
    font-weight: 800;
    padding: 1px 3px;
    border-radius: 2px;
  }

  /* Capa SVG de lineas de conexion */
  svg#connectors {
    position: absolute;
    top: 0;
    left: 0;
    width: 2350px;
    height: 1850px;
    pointer-events: none;
    z-index: 5;
  }
  .rel-line {
    fill: none;
    stroke-width: 1.6;
    stroke-linecap: round;
    opacity: 0.75;
  }
  .line-blue   { stroke: #1E3A8A; }
  .line-indigo { stroke: #4338CA; }
  .line-teal   { stroke: #0D9488; }
  .line-green  { stroke: #15803D; }
  .line-purple { stroke: #7E22CE; }
</style>
</head>
<body>

<!-- Cabecera Oficial -->
<div class="diagram-header">
  <div>
    <div class="diagram-title">MODELO ENTIDAD-RELACIÓN (MER) OFICIAL — SISTEMA DE GESTIÓN DE RESULTADOS (SGR)</div>
    <div class="diagram-subtitle">Ilustre Municipalidad de La Serena | Proyecto Integrado — Base de Datos Relacional en MySQL 8.0 (3FN) con 20 Entidades Estandarizadas</div>
  </div>
  <div class="legend-container">
    <div class="legend-item"><span class="dot dot-blue"></span> Estructura Territorial</div>
    <div class="legend-item"><span class="dot dot-indigo"></span> Seguridad & RBAC</div>
    <div class="legend-item"><span class="dot dot-teal"></span> Ventanilla de Atenciones</div>
    <div class="legend-item"><span class="dot dot-green"></span> Operaciones & Terreno</div>
    <div class="legend-item"><span class="dot dot-purple"></span> Metas & Semáforo</div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- COLUMNA 1: ESTRUCTURA TERRITORIAL (X: 50px) -->
<!-- ========================================================================= -->

<div class="table-card" id="tbl-delegaciones" style="left: 50px; top: 110px; width: 270px;">
  <div class="table-header th-blue"><span>🏛️ delegaciones</span><span class="table-tag">Master</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_delegacion</span><span class="col-type">INT AUTO</span></div>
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

<div class="table-card" id="tbl-territorios" style="left: 50px; top: 440px; width: 270px;">
  <div class="table-header th-blue"><span>📍 territorios</span><span class="table-tag">Sector</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_territorio</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> delegacion_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">descripcion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-juntas_vecinos" style="left: 50px; top: 700px; width: 270px;">
  <div class="table-header th-blue"><span>🏡 juntas_vecinos</span><span class="table-tag">JJVV</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_junta</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> delegacion_id</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> territorio_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">direccion</span><span class="col-type">VARCHAR(200)</span></div>
    <div class="table-row"><span class="col-name">fecha_constitucion</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-participaciones_juntas" style="left: 50px; top: 1010px; width: 270px;">
  <div class="table-header th-blue"><span>👥 participaciones_juntas</span><span class="table-tag">Directiva</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_participacion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> vecino_id</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> junta_id</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">es_dirigente</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">cargo</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">fecha_incorporacion</span><span class="col-type">DATE</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- COLUMNA 2: SEGURIDAD, USUARIOS Y VECINOS (X: 430px) -->
<!-- ========================================================================= -->

<div class="table-card" id="tbl-auth_user" style="left: 430px; top: 110px; width: 260px;">
  <div class="table-header th-indigo"><span>🔐 auth_user</span><span class="table-tag">Auth</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">username</span><span class="col-type">VARCHAR(150) UQ</span></div>
    <div class="table-row"><span class="col-name">password (PBKDF2)</span><span class="col-type">VARCHAR(128)</span></div>
    <div class="table-row"><span class="col-name">email</span><span class="col-type">VARCHAR(254)</span></div>
    <div class="table-row"><span class="col-name">is_superuser</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">is_active</span><span class="col-type">BOOLEAN</span></div>
  </div>
</div>

<div class="table-card" id="tbl-funcionarios" style="left: 430px; top: 380px; width: 260px;">
  <div class="table-header th-indigo"><span>👔 funcionarios</span><span class="table-tag">RRHH</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_funcionario</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> user_id</span><span class="col-type">INT (1:1)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">cargo</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">activo</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">fecha_ingreso</span><span class="col-type">DATE</span></div>
  </div>
</div>

<div class="table-card" id="tbl-perfiles_usuarios" style="left: 430px; top: 660px; width: 260px;">
  <div class="table-header th-indigo"><span>🔑 perfiles_usuarios</span><span class="table-tag">Sesión</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id</span><span class="col-type">BIGINT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> user_id</span><span class="col-type">INT (1:1)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> rol_id</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> delegacion_activa</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">telefono</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">codigo_recuperacion</span><span class="col-type">VARCHAR(6)</span></div>
    <div class="table-row"><span class="col-name">codigo_expiracion</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<div class="table-card" id="tbl-roles" style="left: 430px; top: 960px; width: 260px;">
  <div class="table-header th-indigo"><span>🛡️ roles</span><span class="table-tag">RBAC</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_rol</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">alcance_autorizado</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">permisos</span><span class="col-type">VARCHAR(100)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-vecinos" style="left: 430px; top: 1220px; width: 260px;">
  <div class="table-header th-blue"><span>👤 vecinos (Padrón)</span><span class="table-tag">Ciudadano</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_vecino</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">rut (Módulo 11)</span><span class="col-type">VARCHAR(12) UQ</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">telefono</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">correo</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">direccion</span><span class="col-type">VARCHAR(200)</span></div>
    <div class="table-row"><span class="col-name">territorio</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- COLUMNA 3: CATÁLOGOS Y VENTANILLA DE ATENCIONES (X: 810px) -->
<!-- ========================================================================= -->

<div class="table-card" id="tbl-tipos_atencion" style="left: 810px; top: 110px; width: 260px;">
  <div class="table-header th-teal"><span>📋 tipos_atencion</span><span class="table-tag">Catálogo</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_tipo</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">descripcion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-sub_atenciones" style="left: 810px; top: 380px; width: 260px;">
  <div class="table-header th-teal"><span>📑 sub_atenciones</span><span class="table-tag">Cascada</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_subatencion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-atenciones_ciudadanas" style="left: 800px; top: 660px; width: 280px;">
  <div class="table-header th-teal"><span>🎫 atenciones_ciudadanas</span><span class="table-tag">Ventanilla</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_atencion</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">folio</span><span class="col-type">VARCHAR(20) UQ</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_vecino</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">solicitante</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">rut_solicitante</span><span class="col-type">VARCHAR(12)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_usuario_resp</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<div class="table-card" id="tbl-cargos_tipos" style="left: 810px; top: 1100px; width: 260px;">
  <div class="table-header th-teal"><span>💼 cargos_tipos_gestion</span><span class="table-tag">Matriz</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_cargo_tipo</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">cargo</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">fecha_creacion</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- COLUMNA 4: NÚCLEO OPERATIVO Y TERRENO (X: 1200px) -->
<!-- ========================================================================= -->

<div class="table-card" id="tbl-actividades" style="left: 1200px; top: 110px; width: 320px; border: 2px solid #15803D;">
  <div class="table-header th-green"><span>🎯 actividades (Gestión Central)</span><span class="table-tag">Núcleo</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_actividad</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(30) UQ</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_vecino</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_atencion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_compromiso</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_gestion_social</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">solicitud</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">accion</span><span class="col-type">VARCHAR(255)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">codigo_evidencia</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">tipo_impacto</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">fecha_registro</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<div class="table-card" id="tbl-compromisos_tubo" style="left: 1210px; top: 680px; width: 300px;">
  <div class="table-header th-green"><span>📌 compromisos_tubo (Kanban)</span><span class="table-tag">Tubo</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_compromiso</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20) UQ</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_responsable</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_actividad</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">actividad</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">territorio</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">fecha_compromiso</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">unidad</span><span class="col-type">INT</span></div>
  </div>
</div>

<div class="table-card" id="tbl-gestiones_sociales" style="left: 1210px; top: 1040px; width: 300px;">
  <div class="table-header th-green"><span>🤝 gestiones_sociales</span><span class="table-tag">Social</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_gestion_social</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20) UQ</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_tipo</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_subatencion</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">rut / usuario</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">requiere_visita</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">primera_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">segunda_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">fecha_entrega_informe</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">tercera_gestion</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(30)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-evidencias" style="left: 1210px; top: 1420px; width: 300px;">
  <div class="table-header th-green"><span>📷 evidencias</span><span class="table-tag">Auditoría</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_evidencia</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_actividad</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">archivo_ruta / imagen</span><span class="col-type">FILE</span></div>
    <div class="table-row"><span class="col-name">verificador_valido</span><span class="col-type">BOOLEAN</span></div>
    <div class="table-row"><span class="col-name">tipo_impacto</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">estado_validacion</span><span class="col-type">VARCHAR(30)</span></div>
    <div class="table-row"><span class="col-name">observacion</span><span class="col-type">TEXT</span></div>
    <div class="table-row"><span class="col-name">fecha_revision</span><span class="col-type">DATETIME</span></div>
  </div>
</div>

<!-- ========================================================================= -->
<!-- COLUMNA 5: METAS, PERIODOS Y SEMÁFORO COMUNAL (X: 1720px) -->
<!-- ========================================================================= -->

<div class="table-card" id="tbl-items_metas" style="left: 1720px; top: 110px; width: 280px;">
  <div class="table-header th-purple"><span>🎯 items_metas</span><span class="table-tag">Catálogo</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_item</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">codigo</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">tipo_meta</span><span class="col-type">VARCHAR(20)</span></div>
    <div class="table-row"><span class="col-name">ponderacion</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">estado</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-periodos_evaluacion" style="left: 1720px; top: 380px; width: 280px;">
  <div class="table-header th-purple"><span>📅 periodos_evaluacion</span><span class="table-tag">Trimestre</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_periodo</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row"><span class="col-name">nombre</span><span class="col-type">VARCHAR(50)</span></div>
    <div class="table-row"><span class="col-name">fecha_inicio</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">fecha_cierre</span><span class="col-type">DATE</span></div>
    <div class="table-row"><span class="col-name">dias_totales</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">activo</span><span class="col-type">BOOLEAN</span></div>
  </div>
</div>

<div class="table-card" id="tbl-metas_funcionario" style="left: 1720px; top: 680px; width: 300px; border: 2px solid #7E22CE;">
  <div class="table-header th-purple"><span>📊 metas_funcionario</span><span class="table-tag">Ponderación</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_meta</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_funcionario</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_periodo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">item</span><span class="col-type">VARCHAR(150)</span></div>
    <div class="table-row"><span class="col-name">ponderador (&le; 100%)</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">meta_periodo (> 0)</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">avance_actual</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">porcentaje_cumplimiento</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">cumplimiento_ponderado</span><span class="col-type">DECIMAL(5,2)</span></div>
  </div>
</div>

<div class="table-card" id="tbl-indicadores_delegacion" style="left: 1720px; top: 1040px; width: 280px;">
  <div class="table-header th-purple"><span>🚦 indicadores_delegacion</span><span class="table-tag">Semáforo</span></div>
  <div class="table-body">
    <div class="table-row row-pk"><span class="col-name"><span class="pk-tag">PK</span> id_indicador</span><span class="col-type">INT AUTO</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_delegacion</span><span class="col-type">INT</span></div>
    <div class="table-row row-fk"><span class="col-name"><span class="fk-tag">FK</span> id_periodo</span><span class="col-type">INT</span></div>
    <div class="table-row"><span class="col-name">area</span><span class="col-type">VARCHAR(100)</span></div>
    <div class="table-row"><span class="col-name">avance_porcentaje</span><span class="col-type">DECIMAL(5,2)</span></div>
    <div class="table-row"><span class="col-name">estado_semaforo</span><span class="col-type">VARCHAR(20)</span></div>
  </div>
</div>

<!-- CAPA SVG DE LINEAS CON CALCULOS PRECISOS VIA JAVASCRIPT -->
<svg id="connectors">
  <defs>
    <marker id="arrow-blue" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#1E3A8A"/>
    </marker>
    <marker id="arrow-indigo" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#4338CA"/>
    </marker>
    <marker id="arrow-teal" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#0D9488"/>
    </marker>
    <marker id="arrow-green" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#15803D"/>
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8 5 L 0 8.5 z" fill="#7E22CE"/>
    </marker>
  </defs>
</svg>

<script>
// Definicion estricta y verificada de las relaciones de Clave Foranea reales
const relationships = [
  // Territorio
  { from: 'delegaciones', to: 'territorios', color: 'blue', fromSide: 'bottom', toSide: 'top' },
  { from: 'territorios', to: 'juntas_vecinos', color: 'blue', fromSide: 'bottom', toSide: 'top' },
  { from: 'juntas_vecinos', to: 'participaciones_juntas', color: 'blue', fromSide: 'bottom', toSide: 'top' },
  { from: 'vecinos', to: 'participaciones_juntas', color: 'blue', fromSide: 'left', toSide: 'right' },
  
  // Organizacion & Usuarios
  { from: 'auth_user', to: 'funcionarios', color: 'indigo', fromSide: 'bottom', toSide: 'top' },
  { from: 'auth_user', to: 'perfiles_usuarios', color: 'indigo', fromSide: 'right', toSide: 'right' },
  { from: 'roles', to: 'perfiles_usuarios', color: 'indigo', fromSide: 'top', toSide: 'bottom' },
  { from: 'delegaciones', to: 'funcionarios', color: 'blue', fromSide: 'right', toSide: 'left' },
  { from: 'delegaciones', to: 'perfiles_usuarios', color: 'blue', fromSide: 'right', toSide: 'left' },

  // Atenciones y Catalogos
  { from: 'tipos_atencion', to: 'sub_atenciones', color: 'teal', fromSide: 'bottom', toSide: 'top' },
  { from: 'tipos_atencion', to: 'cargos_tipos', color: 'teal', fromSide: 'right', toSide: 'right' },
  { from: 'sub_atenciones', to: 'atenciones_ciudadanas', color: 'teal', fromSide: 'bottom', toSide: 'top' },
  { from: 'vecinos', to: 'atenciones_ciudadanas', color: 'blue', fromSide: 'right', toSide: 'bottom' },

  // Nucleo Operativo (Actividades)
  { from: 'atenciones_ciudadanas', to: 'actividades', color: 'teal', fromSide: 'right', toSide: 'left' },
  { from: 'funcionarios', to: 'actividades', color: 'indigo', fromSide: 'right', toSide: 'left' },
  { from: 'actividades', to: 'compromisos_tubo', color: 'green', fromSide: 'bottom', toSide: 'top' },
  { from: 'actividades', to: 'gestiones_sociales', color: 'green', fromSide: 'right', toSide: 'right' },
  { from: 'actividades', to: 'evidencias', color: 'green', fromSide: 'left', toSide: 'left' },

  // Metas y Semaforo
  { from: 'periodos_evaluacion', to: 'metas_funcionario', color: 'purple', fromSide: 'bottom', toSide: 'top' },
  { from: 'periodos_evaluacion', to: 'indicadores_delegacion', color: 'purple', fromSide: 'right', toSide: 'right' },
  { from: 'funcionarios', to: 'metas_funcionario', color: 'indigo', fromSide: 'right', toSide: 'left' },
  { from: 'delegaciones', to: 'indicadores_delegacion', color: 'blue', fromSide: 'top', toSide: 'top' }
];

function drawAllConnections() {
  const svg = document.getElementById('connectors');
  relationships.forEach(rel => {
    const elFrom = document.getElementById('tbl-' + rel.from);
    const elTo = document.getElementById('tbl-' + rel.to);
    if (!elFrom || !elTo) return;

    const rFrom = elFrom.getBoundingClientRect();
    const rTo = elTo.getBoundingClientRect();

    let x1, y1, x2, y2;

    // Calcular punto de partida
    if (rel.fromSide === 'bottom') { x1 = rFrom.left + rFrom.width / 2; y1 = rFrom.bottom; }
    else if (rel.fromSide === 'top') { x1 = rFrom.left + rFrom.width / 2; y1 = rFrom.top; }
    else if (rel.fromSide === 'right') { x1 = rFrom.right; y1 = rFrom.top + rFrom.height / 2; }
    else { x1 = rFrom.left; y1 = rFrom.top + rFrom.height / 2; }

    // Calcular punto de llegada
    if (rel.toSide === 'bottom') { x2 = rTo.left + rTo.width / 2; y2 = rTo.bottom; }
    else if (rel.toSide === 'top') { x2 = rTo.left + rTo.width / 2; y2 = rTo.top; }
    else if (rel.toSide === 'right') { x2 = rTo.right; y2 = rTo.top + rTo.height / 2; }
    else { x2 = rTo.left; y2 = rTo.top + rTo.height / 2; }

    // Trazar curva Bezier suave ortogonal
    const dx = Math.abs(x2 - x1);
    const dy = Math.abs(y2 - y1);
    let pathD = '';

    if (rel.fromSide === 'bottom' && rel.toSide === 'top') {
      const cy = (y1 + y2) / 2;
      pathD = `M ${x1} ${y1} C ${x1} ${cy}, ${x2} ${cy}, ${x2} ${y2}`;
    } else if (rel.fromSide === 'right' && rel.toSide === 'left') {
      const cx = (x1 + x2) / 2;
      pathD = `M ${x1} ${y1} C ${cx} ${y1}, ${cx} ${y2}, ${x2} ${y2}`;
    } else if (rel.fromSide === 'right' && rel.toSide === 'right') {
      const maxX = Math.max(x1, x2) + 60;
      pathD = `M ${x1} ${y1} L ${maxX} ${y1} L ${maxX} ${y2} L ${x2} ${y2}`;
    } else if (rel.fromSide === 'left' && rel.toSide === 'left') {
      const minX = Math.min(x1, x2) - 50;
      pathD = `M ${x1} ${y1} L ${minX} ${y1} L ${minX} ${y2} L ${x2} ${y2}`;
    } else if (rel.fromSide === 'top' && rel.toSide === 'top') {
      const minY = Math.min(y1, y2) - 45;
      pathD = `M ${x1} ${y1} L ${x1} ${minY} L ${x2} ${minY} L ${x2} ${y2}`;
    } else {
      pathD = `M ${x1} ${y1} Q ${(x1 + x2)/2} ${y1}, ${x2} ${y2}`;
    }

    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    path.setAttribute('d', pathD);
    path.setAttribute('class', `rel-line line-${rel.color}`);
    path.setAttribute('marker-end', `url(#arrow-${rel.color})`);
    svg.appendChild(path);
  });
}

window.onload = drawAllConnections;
</script>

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

    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    chrome_opts = Options()
    chrome_opts.add_argument("--headless=new")
    chrome_opts.add_argument("--window-size=2400,1900")
    chrome_opts.add_argument("--disable-gpu")
    chrome_opts.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=chrome_opts)
    try:
        url = f"file:///{html_path.replace(os.sep, '/')}"
        print(f"Cargando diagrama en Chrome: {url}")
        driver.get(url)
        time.sleep(2.5) # Esperar a que window.onload dibuje las conexiones matematicas
        driver.save_screenshot(png_path)
        print(f"¡NUEVO MER.png generado exitosamente sin lineas huerfanas en: {png_path}!")
    finally:
        driver.quit()

if __name__ == '__main__':
    renderizar_mer_png()
