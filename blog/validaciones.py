from blog.datos import estados_post

# Validar los datos de un post

def validar_post(post):

    if not isinstance(post, dict):
        return False

    claves_obligatorias = [
        "id", "titulo", "contenido",
        "autor", "tags", "estado"
    ]

    for clave in claves_obligatorias:
        if clave not in post:
            return False

    if not isinstance(post["id"], int):
        return False

    if not isinstance(post["titulo"], str):
        return False

    if post["titulo"].strip() == "":
        return False

    if not isinstance(post["contenido"], str):
        return False

    if post["contenido"].strip() == "":
        return False

    if not isinstance(post["autor"], dict):
        return False

    if "nombre" not in post["autor"]:
        return False

    if not isinstance(post["autor"]["nombre"], str):
        return False

    if post["autor"]["nombre"].strip() == "":
        return False

    if not isinstance(post["tags"], list):
        return False

    for etiqueta in post["tags"]:
        if not isinstance(etiqueta, str):
            return False

    if post["estado"] not in estados_post:
        return False

    return True
