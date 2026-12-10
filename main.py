from blog.datos import posts, etiquetas_blog
from blog.menu import mostrar_menu, pedir_termino, pedir_tag
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_post


# PROGRAMA PRINCIPAL

if __name__ == "__main__":

    while True:

        opcion = mostrar_menu()

        if opcion == 1:

            listar_posts(posts)

        elif opcion == 2:

            termino = pedir_termino()

            if termino == "":
                print("La búsqueda no puede estar vacía.")
            else:
                resultados = buscar_por_titulo(posts, termino)
                if len(resultados) == 0:
                    print("No se encontraron historias con ese título.")
                else:
                    listar_posts(resultados)

        elif opcion == 3:

            tag = pedir_tag(etiquetas_blog)

            if tag == "":
                print("La etiqueta no puede estar vacía.")
            else:
                resultados = filtrar_por_tag(posts, tag)
                if len(resultados) == 0:
                    print("No se encontraron aventuras con esa temática.")
                else:
                    listar_posts(resultados)

        elif opcion == 4:

            print("\nVALIDACIÓN DE PUBLICACIONES")
            print("-" * 60)

            for i in range(len(posts)):

                if validar_post(posts[i]):
                    print(f"Post {i + 1}: Válido")

                else:
                    print(f"Post {i + 1}: Error - datos incorrectos o incompletos")

        elif opcion == 5:

            print("\nNos vemos en una próxima aventura...")
            break

        elif opcion == 0:

            print("Seleccioná una opción del 1 al 5.")

        else:

            print("Opción inexistente. Intentá nuevamente.")
