from blog.datos import cargar_posts, guardar_posts, estados_post, etiquetas_blog
from blog.modelos import Autor, Blog
from blog.menu import mostrar_menu, pedir_termino, pedir_tag, pedir_nuevo_post
from blog.operaciones import listar_posts


if __name__ == '__main__':
    blog = Blog(cargar_posts())
    while True:
        opcion = mostrar_menu()
        if opcion == 1:
            listar_posts(blog.listar_posts())
        elif opcion == 2:
            termino = pedir_termino()
            if termino == '':
                print('La búsqueda no puede estar vacía.')
            else:
                resultados = blog.buscar_por_titulo(termino)
                if len(resultados) == 0:
                    print('No se encontraron historias con ese título.')
                else:
                    listar_posts(resultados)
        elif opcion == 3:
            tag = pedir_tag(etiquetas_blog | blog.obtener_etiquetas())
            if tag == '':
                print('La etiqueta no puede estar vacía.')
            else:
                resultados = blog.filtrar_por_tag(tag)
                if len(resultados) == 0:
                    print('No se encontraron aventuras con esa temática.')
                else:
                    listar_posts(resultados)
        elif opcion == 4:
            titulo, contenido, nombre, bio, tags, estado = pedir_nuevo_post(estados_post)
            autor = Autor(nombre, bio)
            if blog.crear_post(titulo, contenido, autor, tags, estado):
                print('Aventura creada. Usá la opción 6 para guardarla.')
            else:
                print('Error: campos vacíos o datos incorrectos.')
        elif opcion == 5:
            print('\nVALIDACIÓN DE PUBLICACIONES')
            resultados = blog.validar_posts()
            for i in range(len(resultados)):
                if resultados[i]:
                    print(f'Post {i + 1}: Válido')
                else:
                    print(f'Post {i + 1}: Error - datos incorrectos o incompletos')
        elif opcion == 6:
            if guardar_posts(blog.listar_posts()):
                print('Aventuras guardadas correctamente.')
        elif opcion == 7:
            print('\nNos vemos en una próxima aventura...')
            break
        elif opcion == 0:
            print('Seleccioná una opción del 1 al 7.')
        else:
            print('Opción inexistente. Intentá nuevamente.')
