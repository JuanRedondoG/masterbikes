Funcionalidades

Sistema de autenticación y gestión de usuarios con roles (CLIENTE, TECNICO, VENDEDOR, SUPERVISOR).

Catálogo de productos (bicicletas y accesorios).

Sistema de arriendos.

Servicio técnico / reparaciones.

Soporte para despachos, promociones y reportes (en desarrollo).

Interfaz moderna con Bootstrap 5, Font Awesome y modo oscuro/claro.

Requisitos

Python 3.11 o superior

pip (gestor de paquetes)

(Opcional) PostgreSQL si se desea en producción

Instalación

Clonar el repositorio

git clone <URL_DEL_REPO>
cd Master-Bikes-dev


Crear y activar entorno virtual

# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate


Instalar dependencias
Nota: se eliminó chart.js de requirements.txt porque no es un paquete de Python.

pip install -r requirements.txt


Aplicar migraciones

python manage.py migrate


Crear superusuario

python manage.py createsuperuser


Cuando te pida Rol, escribe exactamente uno de estos valores en mayúsculas:

CLIENTE

TECNICO

VENDEDOR

SUPERVISOR

Para el superusuario se recomienda usar SUPERVISOR.

Levantar servidor

python manage.py runserver

URLs principales

Inicio: http://127.0.0.1:8000/

Login: http://127.0.0.1:8000/usuarios/login/

Registro: http://127.0.0.1:8000/usuarios/registro/

Productos: http://127.0.0.1:8000/productos/

Arriendos: http://127.0.0.1:8000/arriendos/

Reparaciones: http://127.0.0.1:8000/reparaciones/

Admin (Django): http://127.0.0.1:8000/admin/