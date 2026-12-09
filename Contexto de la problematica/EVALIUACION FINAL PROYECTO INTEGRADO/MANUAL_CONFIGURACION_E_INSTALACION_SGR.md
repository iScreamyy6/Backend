# 1. REQUISITOS DEL ENTORNO Y VERSIONES

Este manual detalla los pasos reproducibles para instalar, configurar, poblar, ejecutar localmente y desplegar en **AWS EC2** el **Sistema de Gestión de Resultados (SGR)** para la Ilustre Municipalidad de La Serena. Por política de seguridad, **no se incluyen contraseñas, tokens ni llaves privadas reales**.

## 1.1 Software Base y Versiones Verificadas en Producción

| Componente | Versión Verificada | Uso en el Sistema |
| :--- | :--- | :--- |
| **Sistema Operativo Servidor** | Ubuntu 26.04.1 LTS (x86_64) | Host cloud AWS EC2 |
| **Sistema Operativo Local** | Windows 10/11 o Linux | Entorno de desarrollo y pruebas |
| **Python** | 3.14.4 | Intérprete del backend y entorno virtual `venv` |
| **Django** | 6.1.1 | Framework Web MVT principal |
| **Django REST Framework** | >= 3.15.0 | API RESTful v1 (`/api/v1/`) |
| **SimpleJWT** | >= 5.3.0 | Autenticación stateless mediante Bearer Token |
| **drf-spectacular** | >= 0.27.0 | Esquema OpenAPI 3.0 y Swagger UI (`/api/docs/`) |
| **MySQL Server** | 8.4.13 (Ubuntu / InnoDB / utf8mb4) | Motor de base de datos relacional en producción |
| **mysqlclient** | 2.3.0 | Conector nativo Python-MySQL |
| **Nginx** | 1.24+ | Proxy inverso en puerto 80 HTTP y servidor de `/static/` y `/media/` |
| **Pillow** | 13.0.0 | Validación y almacenamiento de evidencias fotográficas |
| **openpyxl / reportlab / pypdf** | 3.1.5 / ReportLab / 6.19.0 | Exportación `.xlsx` y compilación de informes PDF |

---

# 2. INSTALACIÓN LOCAL PASO A PASO

## 2.1 Clonar el Repositorio y Crear Entorno Virtual

```bash
git clone https://github.com/iScreamyy6/Backend.git SGR-Municipalidad
cd SGR-Municipalidad

# En Windows (PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1

# En Linux / Ubuntu:
python3 -m venv venv
source venv/bin/activate
```

## 2.2 Instalar Dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

*(Nota para Linux/Ubuntu: para compilar `mysqlclient` requiere las librerías del sistema `default-libmysqlclient-dev`, `pkg-config` y `build-essential`).*

## 2.3 Archivo de Variables de Entorno de Ejemplo (`.env`)

Copiar `.env.example` hacia `.env` en la raíz del proyecto y completar con credenciales propias del entorno (archivo incluido en `EVALIUACION FINAL PROYECTO INTEGRADO/.env.example`):

```env
SECRET_KEY=<REEMPLAZAR_POR_CLAVE_SECRETA_ALEATORIA_DE_50_CARACTERES>
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# En desarrollo local puede usarse "sqlite" o "mysql"
DB_ENGINE=sqlite
DB_NAME=sgr_municipalidad
DB_USER=<USUARIO_MYSQL_APLICACION>
DB_PASSWORD=<CONTRASENA_SEGURA_MYSQL>
DB_HOST=127.0.0.1
DB_PORT=3306

# Opcional para envío real de PIN 6D vía SMTP TLS
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=<CUENTA_CORREO_INSTITUCIONAL>
EMAIL_HOST_PASSWORD=<CLAVE_DE_APLICACION_SMTP>
DEFAULT_FROM_EMAIL=SGR La Serena <no-reply@laserena.cl>
```

*Nota: si `EMAIL_HOST_USER` y `EMAIL_HOST_PASSWORD` no están definidos, `settings.py` activa automáticamente `console.EmailBackend` para pruebas locales seguras.*

[[PAGEBREAK]]

# 3. CONFIGURACIÓN DE BASE DE DATOS, MIGRACIONES Y DATOS DE PRUEBA

## 3.1 Creación de Base de Datos en MySQL 8.4 (Producción o Local MySQL)

Ejecutar en la consola de MySQL como administrador (`mysql -u root -p`):

```sql
CREATE DATABASE IF NOT EXISTS sgr_municipalidad
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS '<USUARIO_MYSQL_APLICACION>'@'127.0.0.1'
  IDENTIFIED BY '<CONTRASENA_SEGURA_MYSQL>';

GRANT ALL PRIVILEGES ON sgr_municipalidad.*
  TO '<USUARIO_MYSQL_APLICACION>'@'127.0.0.1';

FLUSH PRIVILEGES;
```

## 3.2 Aplicar Migraciones de Django

```bash
python manage.py check
python manage.py migrate
```

Esto crea las 21 tablas del sistema en el esquema configurado, incluyendo las migraciones más recientes `actividades.0011_alter_actividad_estado` y `agenda.0005_alter_compromiso_estado` (5 estados sincronizados).

## 3.3 Carga de Datos Iniciales de Prueba y Usuario Administrador

1. Poblar catálogos base (4 delegaciones, 8 roles institucionales, 3 grupos Django RBAC, tipos/subatenciones, territorios, juntas de vecinos, vecinos, atenciones, gestiones, compromisos, metas y períodos):

```bash
python manage.py poblar_datos
```

2. Opcionalmente, para restablecer los datos limpios canónicos de prueba (24 gestiones, 13 compromisos, 16 metas):

```bash
python poblar_datos_limpios.py
```

3. Crear o actualizar el superusuario administrativo inicial sin exponer claves en el código fuente:

```bash
python manage.py createsuperuser
```

## 3.4 Ejecución y Validación en Entorno Local

```bash
# Levantar servidor local de desarrollo
python manage.py runserver 127.0.0.1:8000

# Validar esquema OpenAPI 3 sin errores
python manage.py spectacular --validate --file nul

# Ejecutar suites automatizadas
python test_api.py
python test_suite.py
```

Acceso local en navegador: `http://127.0.0.1:8000/login/`.

[[PAGEBREAK]]

# 4. DESPLIEGUE EN PRODUCCIÓN SOBRE AWS EC2

## 4.1 Aprovisionamiento de la Instancia y Stack Base

- **Proveedor:** Amazon Web Services (AWS EC2), IP elástica pública: `3.213.246.194`.
- **Sistema Operativo:** Ubuntu 26.04.1 LTS.
- **Security Groups (Firewall AWS):** puertos permitidos `80/TCP` (HTTP público), `22/TCP` (SSH restringido mediante par de llaves `<LLAVE_PRIVADA>.pem`).
- **Directorio de despliegue:** `/home/ubuntu/SGR-Municipalidad`.

Instalación de paquetes base y recolección de archivos estáticos en la instancia:

```bash
sudo apt update && sudo apt install -y python3-venv python3-dev default-libmysqlclient-dev build-essential pkg-config mysql-server nginx
cd /home/ubuntu/SGR-Municipalidad
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
./venv/bin/python manage.py migrate
./venv/bin/python manage.py collectstatic --noinput
```

## 4.2 Servicio Systemd (`sgr-django.service`)

Archivo `/etc/systemd/system/sgr-django.service` (las variables sensibles se inyectan mediante archivo `.env` o `EnvironmentFile` protegido con permisos `600`, nunca expuestas en repositorio):

```ini
[Unit]
Description=SGR Municipalidad Django Server
After=network.target mysql.service

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/SGR-Municipalidad
EnvironmentFile=/home/ubuntu/SGR-Municipalidad/.env
ExecStart=/home/ubuntu/SGR-Municipalidad/venv/bin/python manage.py runserver 0.0.0.0:8000
Restart=always
RestartSec=5
StandardOutput=append:/home/ubuntu/django.log
StandardError=append:/home/ubuntu/django.log

[Install]
WantedBy=multi-user.target
```

Activación e inicio del servicio:

```bash
sudo systemctl daemon-reload
sudo systemctl enable sgr-django
sudo systemctl restart sgr-django
sudo systemctl status sgr-django
```

## 4.3 Configuración de Nginx como Proxy Inverso (Puerto 80)

En `/etc/nginx/sites-enabled/default`:

```nginx
server {
    listen 80 default_server;
    server_name _;

    location /static/ {
        alias /home/ubuntu/SGR-Municipalidad/staticfiles/;
    }

    location /media/ {
        alias /home/ubuntu/SGR-Municipalidad/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Recarga de Nginx:

```bash
sudo nginx -t && sudo systemctl reload nginx
```

## 4.4 Comprobación de Operatividad en Producción

- **URL oficial de acceso al sistema:** `http://3.213.246.194/`
- **Login:** `http://3.213.246.194/login/`
- **Documentación Swagger API:** `http://3.213.246.194/api/docs/`
- **Wireframes Interactivos:** `http://3.213.246.194/wireframes/`

Verificación rápida desde terminal mediante `curl`:

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://3.213.246.194/login/       # Esperado: 200
curl -s -o /dev/null -w "%{http_code}\n" http://3.213.246.194/wireframes/  # Esperado: 200
curl -s -o /dev/null -w "%{http_code}\n" http://3.213.246.194/agenda/      # Esperado: 302 -> /agenda/resumen/
```
