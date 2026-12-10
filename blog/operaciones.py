from blog.validaciones import validar_post

# Mostrar las publicaciones

def listar_posts(lista):

    print("\nTODAS LAS AVENTURAS")
    print("-" * 60)

    if len(lista) == 0:
        print("No hay publicaciones disponibles.")

    for post in lista:

        if validar_post(post):
            print(f"- {post['titulo']}")
            print(f"Autor: {post['autor']['nombre']}")
            print(f"Estado: {post['estado']}")
            print()

        else:
            print("Publicación omitida: contiene datos incorrectos.")


# Buscar publicaciones por título
def buscar_por_titulo(lista, termino):
    termino = termino.strip().lower()
    resultados = []

    if termino == "":
        return resultados

    for post in lista:
        if validar_post(post):
            if termino in post["titulo"].lower():
                resultados.append(post)

    return resultados


# Filtrar publicaciones por etiqueta
def filtrar_por_tag(lista, tag):
    tag = tag.strip().lower()
    resultados = []

    if tag == "":
        return resultados

    for post in lista:
        if validar_post(post):
            for etiqueta in post["tags"]:
                if tag == etiqueta.lower():
                    resultados.append(post)
                    break

    return resultados
