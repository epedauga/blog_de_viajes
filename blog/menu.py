# Mostrar el menú principal

def mostrar_menu():

    print("\n" + "-" * 60)
    print("Descubrí el mundo a través de las aventuras de Dante!")
    print("-" * 60)

    print("1. Descubrí todas las aventuras")
    print("2. Encontrá una historia por su título")
    print("3. Explorá viajes por temática")
    print("4. Crear una nueva aventura")
    print("5. Validar publicaciones")
    print("6. Guardar aventuras en JSON")
    print("7. Cerrar el pasaporte y salir")

    try:
        opcion = int(input("Seleccioná una opción (1-7): "))
        return opcion

    except ValueError:
        print("Error: debés ingresar un número.")
        return 0

def pedir_termino():
    print("\nBUSCAR UNA HISTORIA")
    return input("Ingresá un título o una palabra: ").strip()


def pedir_tag(etiquetas):
    print("\nEXPLORAR POR TEMÁTICA")
    print("Etiquetas disponibles:")

    for etiqueta in etiquetas:
        print(f"- {etiqueta}")

    return input("Ingresá una temática: ").strip()


def pedir_nuevo_post(estados):
    print("\nCREAR UNA NUEVA AVENTURA")
    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()
    nombre = input("Nombre del autor: ").strip()
    bio = input("Biografía del autor: ").strip()
    entrada = input("Etiquetas separadas por comas: ").strip()
    tags = []
    for etiqueta in entrada.split(","):
        if etiqueta.strip() != "":
            tags.append(etiqueta.strip())
    print("Estados disponibles:", estados)
    estado = input("Estado: ").strip().capitalize()
    return titulo, contenido, nombre, bio, tags, estado
