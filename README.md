# Blog de viajes y aventuras

Sistema de blog por consola que permite listar publicaciones, buscar por título,
filtrar por etiqueta, validar publicaciones y salir.

## Ejecución

Abrir la carpeta del proyecto en VS Code y ejecutar desde su terminal:

```bash
python main.py
```

No requiere bibliotecas externas.

## Estructura

- `main.py`: coordina el menú y las funciones.
- `blog/__init__.py`: identifica el paquete.
- `blog/datos.py`: perfil del autor, estados, etiquetas y publicaciones.
- `blog/menu.py`: menú y entradas del usuario.
- `blog/operaciones.py`: listado, búsqueda y filtrado.
- `blog/validaciones.py`: validación de publicaciones.

El cuarto post no tiene contenido intencionalmente para probar la validación.
