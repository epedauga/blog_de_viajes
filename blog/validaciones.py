from blog.datos import estados_post
from blog.modelos import Autor, Post


def validar_post(post):
    if not isinstance(post, Post):
        return False
    if not isinstance(post.id, int):
        return False
    if not isinstance(post.titulo, str) or post.titulo.strip() == '':
        return False
    if not isinstance(post.contenido, str) or post.contenido.strip() == '':
        return False
    if not isinstance(post.autor, Autor):
        return False
    if not isinstance(post.autor.nombre, str) or post.autor.nombre.strip() == '':
        return False
    if not isinstance(post.autor.bio, str) or post.autor.bio.strip() == '':
        return False
    if not isinstance(post.tags, list) or len(post.tags) == 0:
        return False
    for etiqueta in post.tags:
        if not isinstance(etiqueta, str) or etiqueta.strip() == '':
            return False
    if post.estado not in estados_post:
        return False
    return True
