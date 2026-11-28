"""
Script automatizado para capturar pantallazos reales y precisos del sistema Django
usando wsgiref + Selenium con Chrome headless a resolucion 1440x900.
"""

import os
import sys
import time
import threading
from wsgiref.simple_server import make_server, WSGIRequestHandler

class SilentHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        pass

def run_django_server(port=8888):
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Municipalidad.settings')
    import django
    django.setup()
    from django.core.wsgi import get_wsgi_application
    app = get_wsgi_application()
    httpd = make_server('127.0.0.1', port, app, handler_class=SilentHandler)
    httpd.serve_forever()

def capture_all_screenshots():
    out_dir = os.path.abspath(os.path.join(
        os.path.dirname(__file__),
        "Contexto de la problematica", "02_Modelamiento_y_Diseno", "Pantallazos_Sistema_Real"
    ))
    os.makedirs(out_dir, exist_ok=True)

    port = 8888
    t = threading.Thread(target=run_django_server, args=(port,), daemon=True)
    t.start()
    time.sleep(2)
    print(f"Servidor Django iniciado en: http://127.0.0.1:{port}/")

    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By

    chrome_opts = Options()
    chrome_opts.add_argument("--headless=new")
    chrome_opts.add_argument("--window-size=1440,900")
    chrome_opts.add_argument("--disable-gpu")
    chrome_opts.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=chrome_opts)

    try:
        base_url = f"http://127.0.0.1:{port}"

        # 1. Login
        print("Capturando 01_login.png...")
        driver.get(f"{base_url}/login/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "01_login.png"))

        # Autenticacion como admin
        print("Iniciando sesion como admin...")
        u_input = driver.find_element(By.NAME, "username")
        p_input = driver.find_element(By.NAME, "password")
        u_input.send_keys("admin")
        p_input.send_keys("admin")
        btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        btn.click()
        time.sleep(2)

        # 2. Dashboard Comunal
        print("Capturando 02_dashboard_comunal.png...")
        driver.get(f"{base_url}/")
        time.sleep(2)
        driver.save_screenshot(os.path.join(out_dir, "02_dashboard_comunal.png"))

        # 3. Atenciones Ciudadanas (Listado)
        print("Capturando 03_atenciones_lista.png...")
        driver.get(f"{base_url}/atenciones/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "03_atenciones_lista.png"))

        # 4. Formulario Crear Atencion
        print("Capturando 04_atencion_crear.png...")
        driver.get(f"{base_url}/atenciones/nueva/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "04_atencion_crear.png"))

        # 5. Tubo de Trabajo (Agenda y Compromisos en Terreno)
        print("Capturando 05_tubo_trabajo.png...")
        driver.get(f"{base_url}/agenda/")
        time.sleep(2)
        driver.save_screenshot(os.path.join(out_dir, "05_tubo_trabajo.png"))

        # 6. Resumen de Tubo de Trabajo / Tablero
        print("Capturando 06_tubo_resumen.png...")
        driver.get(f"{base_url}/agenda/resumen/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "06_tubo_resumen.png"))

        # 7. Gestor Social (Fichas Sociales)
        print("Capturando 07_gestor_social.png...")
        driver.get(f"{base_url}/actividades/social/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "07_gestor_social.png"))

        # 8. Asignacion de Metas a Funcionarios
        print("Capturando 08_metas_asignaciones.png...")
        driver.get(f"{base_url}/resultados/asignaciones/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "08_metas_asignaciones.png"))

        # 9. Semaforo Comunal y Metas
        print("Capturando 09_semaforo_metas.png...")
        driver.get(f"{base_url}/resultados/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "09_semaforo_metas.png"))

        # 10. Bandeja de Evidencias
        print("Capturando 10_bandeja_evidencias.png...")
        driver.get(f"{base_url}/actividades/evidencias/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "10_bandeja_evidencias.png"))

        # 11. Mantenedor de Delegaciones
        print("Capturando 11_mantenedor_delegaciones.png...")
        driver.get(f"{base_url}/mantenedores/delegaciones/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "11_mantenedor_delegaciones.png"))

        # 12. Mantenedor de Vecinos
        print("Capturando 12_mantenedor_vecinos.png...")
        driver.get(f"{base_url}/mantenedores/vecinos/")
        time.sleep(1.5)
        driver.save_screenshot(os.path.join(out_dir, "12_mantenedor_vecinos.png"))

        # 13. Wireframe Interactivo (Artefacto Oficial)
        print("Capturando 13_wireframe_interactivo.png...")
        driver.get(f"{base_url}/wireframes/")
        time.sleep(2)
        driver.save_screenshot(os.path.join(out_dir, "13_wireframe_interactivo.png"))

        # 14. Swagger UI (API RESTful)
        print("Capturando 14_swagger_api.png...")
        driver.get(f"{base_url}/api/swagger/")
        time.sleep(2.5)
        driver.save_screenshot(os.path.join(out_dir, "14_swagger_api.png"))

        print("¡Todas las capturas del sistema real fueron tomadas con exito total!")

    finally:
        driver.quit()

if __name__ == '__main__':
    capture_all_screenshots()
