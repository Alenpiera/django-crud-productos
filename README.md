# Sistema de Gestión de Productos (CRUD Django)

Este es un proyecto monolítico desarrollado en Django que implementa un sistema CRUD (Crear, Leer, Actualizar, Eliminar) para la gestión de productos.

## Características

* **Listado de productos:** Vista general con todos los registros.
* **Detalle de producto:** Vista individual con información completa.
* **Creación y Edición:** Formularios validados para gestionar el inventario.
* **Eliminación:** Confirmación de seguridad antes de borrar registros.
* **Tecnologías:** Python, Django 4.x, SQLite, HTML5, CSS.

## Pre-requisitos

* Python 3.8 o superior
* Git

## Instalación y Configuración

Sigue estos pasos para ejecutar el proyecto en tu computadora local:

1. Clonar el repositorio

git clone [https://github.com/Alenpiera/django-crud-productos.git](https://github.com/Alenpiera/django-crud-productos.git)

cd crud_django

2. Crear y activar el entorno virtual

En Windows:

python -m venv venv
venv\Scripts\activate

En macOS/Linux:

python3 -m venv venv
source venv/bin/activate

3. Instalar dependencias

pip install -r requirements.txt

4. Realizar migraciones
"Esto creará la base de datos db.sqlite3 localmente."

python manage.py migrate

5. Ejecutar el servidor

python manage.py runserver
Visita http://127.0.0.1:8000/ en tu navegador para ver la aplicación.

### Estructura del Proyecto

El proyecto sigue la arquitectura estándar de Django (MVT):

mi_tienda/: Configuración principal (settings, urls).
productos/: Aplicación con los modelos, vistas y templates.
templates/: Archivos HTML para el frontend.

### Autor

Enrique Piedrahita - Desarrollo Inicial