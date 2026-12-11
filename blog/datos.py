import json
from blog.modelos import Autor, Post

estados_post = ('Publicado', 'Borrador', 'Archivado')
etiquetas_blog = {'Viajes', 'Destinos', 'Fotografía', 'Gastronomía', 'Aventura',
                  'Turismo', 'Playas', 'Culturas', 'Naturaleza'}


def cargar_posts():
    posts = []
    try:
        with open('posts.json', 'r', encoding='utf-8') as archivo:
            datos = json.load(archivo)
        if not isinstance(datos, list):
            print('Error: el JSON debe contener una lista de publicaciones.')
            return posts
        for dato in datos:
            try:
                autor = dato['autor']
                nuevo_autor = Autor(autor['nombre'], autor['bio'], autor.get('email', ''),
                                    autor.get('isActive', True), autor.get('foto_perfil', ''),
                                    autor.get('redes_sociales', {}))
                post = Post(dato['id'], dato['titulo'], dato['contenido'], nuevo_autor,
                            dato['tags'], dato['estado'])
                if not isinstance(post.id, int):
                    print('Publicación omitida: ID incorrecto.')
                else:
                    posts.append(post)
            except (KeyError, TypeError, AttributeError):
                print('Publicación omitida: datos incompletos o incorrectos.')
    except FileNotFoundError:
        print('No existe posts.json. El blog comienza vacío.')
    except (ValueError, OSError):
        print('No se pudo leer posts.json: archivo vacío, inválido o inaccesible.')
    return posts


def guardar_posts(posts):
    try:
        datos = []
        for post in posts:
            datos.append(post.a_diccionario())
        texto = json.dumps(datos, indent=4, ensure_ascii=False)
        with open('posts.json', 'w', encoding='utf-8') as archivo:
            archivo.write(texto)
        return True
    except (AttributeError, TypeError, ValueError, OSError):
        print('Error: no se pudieron convertir o guardar las publicaciones.')
        return False
