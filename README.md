# Blog de viajes y aventuras

Preentrega 10: CRUD de posts con imágenes.

## Descripción

Proyecto de un blog de viajes y aventuras desarrollado con Python y Django.

Se conservan las páginas Inicio y Acerca de y se incorpora un listado dinámico de publicaciones almacenadas en SQLite.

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

## Base de datos y administración

Desde la raíz del proyecto, con el entorno virtual activado:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

Iniciar el servidor y entrar a `http://127.0.0.1:8000/admin/` con el usuario creado. En Posts, agregar al menos tres publicaciones con distintos estados. Inicio muestra solo las publicadas; Publicaciones muestra todos los estados para gestionarlos. Ambos listados ordenan de la más reciente a la más antigua. La base de datos y las credenciales se mantienen localmente.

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

Páginas disponibles: `/`, `/acerca-de/`, `/posts/` y `/admin/`.

## Cambios respecto a la preentrega 8

- Modelo Post con título, contenido, autor, fecha de creación y estado.
- Migración inicial del modelo y configuración de PostAdmin.
- Consultas ORM y listado dinámico en Inicio y Publicaciones.
- Se conservan la plantilla base, los estilos y el blog por consola.

## Cambios respecto a la preentrega 9

- Formulario PostForm para crear y editar publicaciones.
- Listado, detalle, creación, edición y eliminación con confirmación.
- Campo imagen opcional y nueva migración.
- Pillow y configuración de archivos media.

## Probar el CRUD y las imágenes

Con el servidor iniciado, entrar a `/posts/` y elegir Crear publicación. Completar título, contenido, autor y estado; seleccionar una imagen si se desea y guardar. El detalle muestra la imagen cuando existe. Desde el detalle se puede editar, cambiar la imagen o eliminar el post con confirmación. También se puede crear un post sin imagen.

`MEDIA_URL` es `/media/` y `MEDIA_ROOT` es `BASE_DIR / 'media'`. Django guarda las imágenes en `media/posts/` y las sirve durante el desarrollo. La carpeta media y la base SQLite son locales y no se suben al repositorio.

Este checkpoint no incorpora autenticación ni permisos para el CRUD; está destinado a ejecución local de desarrollo.
