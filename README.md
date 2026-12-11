# Blog de viajes y aventuras

Preentrega 6: blog por consola con programación orientada a objetos y persistencia JSON.

## Ejecución

Abrir la carpeta del proyecto en VS Code y ejecutar desde su terminal:

```bash
python main.py
```

No requiere bibliotecas externas.

## Estructura

- `main.py`: crea el blog y coordina el menú.
- `blog/__init__.py`: identifica el paquete.
- `blog/modelos.py`: clases Autor, Post y Blog. Autor representa al autor, Post representa una publicación con un objeto Autor y Blog administra una lista de objetos Post.
- `blog/datos.py`: carga diccionarios desde JSON, reconstruye objetos y guarda publicaciones convertidas a diccionarios.
- `blog/menu.py`: menú y entradas del usuario.
- `blog/operaciones.py`: presentación de publicaciones en consola.
- `blog/validaciones.py`: validación de objetos Post.
- `posts.json`: publicaciones guardadas.

## Cambios respecto a la preentrega 5

Las publicaciones ahora son objetos. Las búsquedas y filtros son métodos de Blog que retornan listas. Se incorporaron la creación de publicaciones y el guardado manual (opción 6). Al iniciar se cargan los datos del JSON; al salir no se guardan automáticamente. Si el archivo falta o es inválido, se informa el problema. No guardar sobre un archivo inválido si se desea recuperar su contenido original.

El cuarto post conserva el contenido vacío intencionalmente para probar la validación. Se mantiene en el JSON, pero se omite del listado y las búsquedas, como en la entrega anterior.
