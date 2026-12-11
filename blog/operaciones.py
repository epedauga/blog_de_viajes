from blog.validaciones import validar_post

# Mostrar las publicaciones

def listar_posts(lista):

    print("\nTODAS LAS AVENTURAS")
    print("-" * 60)

    if len(lista) == 0:
        print("No hay publicaciones disponibles.")

    for post in lista:

        if validar_post(post):
            print(f"- {post.titulo}")
            print(f"Autor: {post.autor.nombre}")
            print(f"Estado: {post.estado}")
            print()

        else:
            print("Publicación omitida: contiene datos incorrectos.")


