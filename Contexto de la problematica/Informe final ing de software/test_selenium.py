"""
Suite de Pruebas Automatizadas E2E con Selenium WebDriver (Chrome Headless)
Sistema de Gestion de Resultados (SGR) - Municipalidad de La Serena
Evaluacion 4 Ingenieria de Software (Plan y Proceso de Testeo)

Pruebas cubiertas (Caja Negra, Integracion DOM/BD, RBAC ISO 27001, Kanban 5 estados y Responsividad):
  - SEL-01: Autenticacion UI (rechazo credenciales invalidas + login exitoso como Administrador)
  - SEL-02: Control de Acceso RBAC y Proteccion sin sesion / Minimos Privilegios (ISO 27001 A.9)
  - SEL-03: Creacion real en navegador de Gestion Unificada + Derivacion a Tubo Kanban (DOM -> MySQL/SQLite)
  - SEL-04: Tablero Kanban 5 Columnas y Sincronizacion Bidireccional 1-a-1 (/agenda/resumen/ -> /actividades/)
  - SEL-05: Redireccion /agenda/ -> /agenda/resumen/, filtro /actividades/?filtro=tubo y Mis Metas operador
  - SEL-06: Compatibilidad Responsiva (1440x900 y 390x844) + Swagger UI (/api/docs/)

Nota de idempotencia: Al inicio y en finally elimina cualquier residuo de prueba Selenium,
garantizando 0 alteraciones sobre la base de datos.
"""

import os
import sys
import time
import threading
from datetime import timedelta
from wsgiref.simple_server import make_server, WSGIRequestHandler

# Raiz del proyecto Django
SUITE_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.abspath(os.path.join(SUITE_DIR, "..", ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Municipalidad.settings")

import django
django.setup()

from django.core.wsgi import get_wsgi_application
from django.test import Client
from django.utils import timezone
from django.contrib.auth.models import User
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from organizacion.models import Delegacion, Rol, PerfilUsuario, Funcionario
from actividades.models import Vecino, Actividad, Evidencia
from agenda.models import Compromiso


MARKER_SOLICITANTE = "Vecino Selenium E2E"


class SilentHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        pass


def start_local_server(port=8891):
    app = get_wsgi_application()
    httpd = make_server("127.0.0.1", port, app, handler_class=SilentHandler)
    httpd.serve_forever()


def snapshot_counts():
    return {
        "Vecino": Vecino.objects.count(),
        "Actividad": Actividad.objects.count(),
        "Evidencia": Evidencia.objects.count(),
        "Compromiso": Compromiso.objects.count(),
        "User": User.objects.count(),
    }


def cleanup_selenium_artifacts():
    acts = list(Actividad.objects.filter(solicitante=MARKER_SOLICITANTE))
    for a in acts:
        comp = a.id_compromiso
        Evidencia.objects.filter(id_actividad=a).delete()
        a.delete()
        if comp:
            comp.delete()
    Compromiso.objects.filter(solicitante=MARKER_SOLICITANTE).delete()
    Vecino.objects.filter(nombre=MARKER_SOLICITANTE).delete()


def inject_session(driver, base_url, username):
    user = User.objects.get(username=username)
    c = Client(SERVER_NAME="127.0.0.1")
    c.force_login(user)
    driver.get(f"{base_url}/login/")
    driver.delete_all_cookies()
    for name, morsel in c.cookies.items():
        driver.add_cookie({"name": name, "value": morsel.value, "path": "/"})


def run_selenium_suite():
    cleanup_selenium_artifacts()
    baseline = snapshot_counts()

    evid_dir = os.path.join(SUITE_DIR, "evidencias_selenium")
    os.makedirs(evid_dir, exist_ok=True)

    port = 8891
    srv_thread = threading.Thread(target=start_local_server, args=(port,), daemon=True)
    srv_thread.start()
    time.sleep(1.5)
    base_url = f"http://127.0.0.1:{port}"

    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1440,900")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=opts)
    wait = WebDriverWait(driver, 10)
    results = []
    t0_all = time.time()

    try:
        print("=" * 78)
        print("INICIANDO SUITE AUTOMATIZADA E2E CON SELENIUM WEBDRIVER - SGR LA SERENA")
        print("=" * 78)
        print(f"Snapshot inicial BD: {baseline}")

        # ------------------------------------------------------------------
        # SEL-01: Login invalido en formulario real + Acceso autenticado Admin
        # ------------------------------------------------------------------
        t0 = time.time()
        driver.get(f"{base_url}/login/")
        wait.until(EC.presence_of_element_located((By.NAME, "username")))
        driver.find_element(By.NAME, "username").send_keys("admin")
        driver.find_element(By.NAME, "password").send_keys("clave_incorrecta_selenium")
        driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(0.8)
        assert "/login/" in driver.current_url, f"Debio permanecer en /login/, URL actual: {driver.current_url}"
        assert "Acceso al Sistema SGR" in driver.page_source

        inject_session(driver, base_url, "admin")
        driver.get(f"{base_url}/")
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "nav")))
        src_home = driver.page_source
        assert "Ilustre Municipalidad de La Serena" in src_home
        assert "Mantenedores CRUD" in src_home
        driver.save_screenshot(os.path.join(evid_dir, "SEL01_dashboard_admin.png"))
        results.append(("SEL-01", "Autenticacion UI (rechazo invalido + sesion Admin)", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-01 Aprobado ({results[-1][3]}s)")

        # ------------------------------------------------------------------
        # SEL-02: Proteccion de rutas sin sesion y bloqueo RBAC Administrativo
        # ------------------------------------------------------------------
        t0 = time.time()
        driver.delete_all_cookies()
        driver.get(f"{base_url}/mantenedores/usuarios/")
        time.sleep(0.6)
        assert "/login/" in driver.current_url, "Ruta protegida sin sesion no redirigio a /login/"

        inject_session(driver, base_url, "flash")
        driver.get(f"{base_url}/mantenedores/usuarios/")
        time.sleep(0.8)
        assert "/mantenedores/usuarios/" not in driver.current_url, "Operador Administrativo pudo acceder a Usuarios"
        driver.get(f"{base_url}/")
        src_flash = driver.page_source
        assert "Mis Metas" in src_flash, "Menu Mis Metas no visible para Administrativo"
        assert "Mi Progreso en Metas Institucionales" in src_flash
        driver.save_screenshot(os.path.join(evid_dir, "SEL02_rbac_flash_metas.png"))
        results.append(("SEL-02", "Proteccion RBAC sin sesion, bloqueo Usuarios y Mis Metas", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-02 Aprobado ({results[-1][3]}s)")

        # ------------------------------------------------------------------
        # SEL-03: Creacion de Gestion + Derivacion a Tubo desde DOM real
        # ------------------------------------------------------------------
        t0 = time.time()
        inject_session(driver, base_url, "admin")
        driver.get(f"{base_url}/actividades/nueva/")
        wait.until(EC.presence_of_element_located((By.ID, "formGestion")))

        sel_resp = Select(driver.find_element(By.ID, "responsable"))
        if len(sel_resp.options) > 1:
            sel_resp.select_by_index(1)

        driver.find_element(By.ID, "rut_solicitante").send_keys("18.765.432-1")
        driver.find_element(By.ID, "solicitante").send_keys(MARKER_SOLICITANTE)
        driver.find_element(By.ID, "telefono").send_keys("+56 9 8765 4321")
        driver.find_element(By.ID, "direccion").send_keys("Calle Prueba Selenium 123, La Serena")

        sel_item = Select(driver.find_element(By.ID, "item_evaluacion"))
        if len(sel_item.options) > 1:
            sel_item.select_by_index(1)

        Select(driver.find_element(By.ID, "estado")).select_by_value("Ingresado")
        driver.find_element(By.ID, "solicitud").send_keys("Solicitud E2E creada via Selenium WebDriver para prueba funcional")
        driver.find_element(By.ID, "accion").send_keys("Derivacion y validacion automatizada en Tubo Kanban")

        chk_tubo = driver.find_element(By.ID, "toggleTubo")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", chk_tubo)
        time.sleep(0.3)
        if not chk_tubo.is_selected():
            driver.execute_script("arguments[0].click();", chk_tubo)
        wait.until(EC.visibility_of_element_located((By.ID, "fecha_compromiso")))
        fecha_lim = (timezone.now().date() + timedelta(days=5)).strftime("%Y-%m-%d")
        driver.execute_script("document.getElementById('fecha_compromiso').value = arguments[0];", fecha_lim)
        driver.find_element(By.ID, "area_apoyo").send_keys("QA Automatizado")

        btn_submit = driver.find_element(By.CSS_SELECTOR, "#formGestion button[type='submit']")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn_submit)
        time.sleep(0.3)
        driver.execute_script("arguments[0].click();", btn_submit)
        time.sleep(1.5)

        act = Actividad.objects.filter(solicitante=MARKER_SOLICITANTE).first()
        assert act is not None, "La gestion creada desde Selenium no se persistio en BD"
        assert act.ingreso_tubo is True and act.id_compromiso is not None, "No se genero Compromiso en Tubo"
        assert act.estado == "Ingresado" and act.id_compromiso.estado == "INGRESADO"
        driver.save_screenshot(os.path.join(evid_dir, "SEL03_gestion_creada.png"))
        results.append(("SEL-03", f"Creacion UI Gestion + Tubo ({act.codigo} / {act.id_compromiso.codigo})", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-03 Aprobado ({act.codigo} -> {act.id_compromiso.codigo}, {results[-1][3]}s)")

        # ------------------------------------------------------------------
        # SEL-04: Tablero Kanban 5 columnas + Sync bidireccional 1-a-1 en UI
        # ------------------------------------------------------------------
        t0 = time.time()
        driver.get(f"{base_url}/agenda/resumen/")
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "tubo-grilla-5")))
        kb_src = driver.page_source
        assert "1. Ingresados" in kb_src
        assert "2. Pendientes" in kb_src
        assert "3. En Proceso" in kb_src
        assert "4. Atrasadas" in kb_src
        assert "5. Realizados" in kb_src
        assert "Vista Lista" not in kb_src, "Aun existe boton redundante Vista Lista"
        assert "Lista de Gestiones en Tubo" not in kb_src, "Aun existe enlace Lista de Gestiones en Tubo"
        assert act.id_compromiso.codigo in kb_src, "Tarjeta nueva no visible en Kanban"

        # Mover estado desde URL de transicion Kanban en navegador y verificar sync a Actividad
        comp_id = act.id_compromiso.pk
        driver.get(f"{base_url}/agenda/cambiar-estado/{comp_id}/ATRASADO/")
        time.sleep(0.8)
        act.refresh_from_db()
        act.id_compromiso.refresh_from_db()
        assert act.id_compromiso.estado == "ATRASADO" and act.estado == "Atrasado", "Fallo sync ATRASADO <-> Atrasado"

        driver.get(f"{base_url}/agenda/cambiar-estado/{comp_id}/REALIZADO/")
        time.sleep(0.8)
        act.refresh_from_db()
        act.id_compromiso.refresh_from_db()
        assert act.id_compromiso.estado == "REALIZADO" and act.estado == "Realizado", "Fallo sync REALIZADO <-> Realizado"
        driver.save_screenshot(os.path.join(evid_dir, "SEL04_kanban_5_columnas.png"))
        results.append(("SEL-04", "Tablero Kanban 5 columnas y sync 1-a-1 (Ingresado->Atrasado->Realizado)", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-04 Aprobado ({results[-1][3]}s)")

        # ------------------------------------------------------------------
        # SEL-05: Redireccion /agenda/ -> /agenda/resumen/ y filtro /actividades/?filtro=tubo
        # ------------------------------------------------------------------
        t0 = time.time()
        driver.get(f"{base_url}/agenda/")
        time.sleep(0.8)
        assert "/agenda/resumen/" in driver.current_url, f"/agenda/ no redirigio a /agenda/resumen/: {driver.current_url}"

        driver.get(f"{base_url}/actividades/?filtro=tubo")
        time.sleep(0.8)
        lista_src = driver.page_source
        assert act.codigo in lista_src, "Gestion derivada no aparece bajo /actividades/?filtro=tubo"
        driver.save_screenshot(os.path.join(evid_dir, "SEL05_filtro_tubo_gestiones.png"))
        results.append(("SEL-05", "Redirect /agenda/ -> Kanban y filtro /actividades/?filtro=tubo", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-05 Aprobado ({results[-1][3]}s)")

        # ------------------------------------------------------------------
        # SEL-06: Compatibilidad Responsiva (1440x900 / 390x844) y Swagger UI
        # ------------------------------------------------------------------
        t0 = time.time()
        driver.set_window_size(390, 844)
        for path_mob in ["/", "/actividades/", "/agenda/resumen/"]:
            driver.get(f"{base_url}{path_mob}")
            time.sleep(0.7)
            assert "Server Error (500)" not in driver.page_source
        driver.save_screenshot(os.path.join(evid_dir, "SEL06_movil_responsivo.png"))

        driver.set_window_size(1440, 900)
        driver.get(f"{base_url}/api/docs/")
        time.sleep(2.0)
        assert "SGR Municipalidad de La Serena - API RESTful" in driver.page_source
        driver.save_screenshot(os.path.join(evid_dir, "SEL06_swagger_ui.png"))
        results.append(("SEL-06", "Compatibilidad responsiva (390x844 y 1440x900) + Swagger UI", "Aprobado", round(time.time() - t0, 2)))
        print(f"[OK] SEL-06 Aprobado ({results[-1][3]}s)")

    finally:
        driver.quit()
        cleanup_selenium_artifacts()
        final = snapshot_counts()
        print("\n" + "-" * 78)
        print("RESUMEN EJECUCION SELENIUM WEBDRIVER:")
        for cid, desc, st, secs in results:
            print(f"  {cid} | {st:<8} | {secs:>5.2f}s | {desc}")
        print(f"Tiempo total Selenium: {round(time.time() - t0_all, 2)}s")
        print(f"Verificacion Idempotencia BD: Inicial={baseline} | Final={final}")
        assert baseline == final, f"Discrepancia tras Selenium: {final} != {baseline}"
        print("[OK - LIMPIO] Base de datos restaurada sin residuos tras pruebas Selenium.")
        print("=" * 78)


if __name__ == "__main__":
    run_selenium_suite()
