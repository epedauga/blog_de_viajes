# Blog de viajes y aventuras

Preentrega 8: primer sitio Django con URLs, templates y static.

## Descripción

Proyecto de un blog de viajes y aventuras desarrollado con Python y Django.

En esta preentrega se incorporan las páginas Inicio y Acerca de, conectadas con rutas, vistas, templates y CSS.

Se conserva el blog por consola desarrollado en las preentregas anteriores, con programación orientada a objetos y persistencia JSON.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/epedauga/blog_de_viajes.git
```

Ingresar a la carpeta del repositorio:

```bash
cd blog_de_viajes
```

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de Django

Ejecutar desde la terminal:

```bash
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

Para detener el servidor, presionar Ctrl + C.

## Configuración del proyecto

- Python: 3.12 o superior, compatible con la versión de Django indicada en requirements.txt.
- Django: 6.1.4.
- Proyecto Django: blog_project.
- Aplicación principal: posts.
- Idioma: español de Argentina.
- Zona horaria: America/Argentina/Buenos_Aires.

## Estructura

### Django

- `manage.py`: archivo de administración y ejecución de Django.
- `blog_project/`: configuración general del proyecto.
- `blog_project/settings.py`: configuración de aplicaciones, idioma y zona horaria.
- `blog_project/urls.py`: rutas principales del proyecto.
- `posts/`: aplicación destinada a las publicaciones del blog.
- `requirements.txt`: dependencias del proyecto.
- `.gitignore`: archivos y carpetas excluidos del repositorio.

### Blog por consola

- `main.py`: crea el blog y coordina el menú.
- `blog/__init__.py`: identifica el paquete.
- `blog/modelos.py`: clases Autor, Post y Blog.
- `blog/datos.py`: carga y guardado de publicaciones en JSON.
- `blog/menu.py`: menú y entradas del usuario.
- `blog/operaciones.py`: presentación de publicaciones en consola.
- `blog/validaciones.py`: validación de objetos Post.
- `posts.json`: publicaciones guardadas.

## Ejecución del blog por consola

```bash
python main.py
```

El blog por consola conserva las funcionalidades de la preentrega 6: listado de publicaciones, búsqueda por título, filtrado por etiquetas, validación, creación de publicaciones y guardado manual en JSON.

El cuarto post conserva el contenido vacío intencionalmente para probar la validación.

## Cambios respecto a la preentrega 6 (preentrega 7)

- Instalación de Django en un entorno virtual.
- Creación del proyecto blog_project.
- Creación y registro de la aplicación posts.
- Configuración del idioma y la zona horaria.
- Incorporación de los archivos .gitignore y requirements.txt.
- Actualización de la documentación.

## Cambios respecto a la preentrega 7

- Rutas de la aplicación en `posts/urls.py`, conectadas mediante `include()`.
- Vistas de Inicio y Acerca de en `posts/views.py`.
- Plantilla base y páginas hijas en `posts/templates/posts/`.
- CSS en `posts/static/posts/css/estilos.css`.
- Corrección de la configuración `EMAIL_BACKEND`.

Páginas disponibles: `/` y `/acerca-de/`.

Los modelos propios, formularios y consultas a la base de datos se incorporarán en las próximas unidades.