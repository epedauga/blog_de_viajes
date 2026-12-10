
# BLOG DE VIAJES Y AVENTURAS
# Preentrega 5


# PERFIL DEL AUTOR

perfil_autor = {
    "nombre": "Dante Viajero",
    "email": "Dante@viajes.com",
    "bio": "Apasionado por los viajes y la fotografía. Comparto mis experiencias y consejos para explorar el mundo.",
    "isActive": True,
    "foto_perfil": "dante_viajero.png",
    "redes_sociales": {
        "twitter": "@danteviajero",
        "instagram": "@danteviajero",
        "facebook": "facebook.com/danteviajero"
    }
}


# ESTADOS Y ETIQUETAS

estados_post = ("Publicado", "Borrador", "Archivado")

etiquetas_blog = {
    "Viajes",
    "Destinos",
    "Fotografía",
    "Gastronomía",
    "Aventura",
    "Turismo",
    "Playas",
    "Culturas",
    "Naturaleza"
}


# PUBLICACIONES

posts = [
    {
        "id": 1,
        "titulo": "Viajes y Gastronomía: Una combinación perfecta",
        "contenido": "Explorar nuevos destinos no solo significa descubrir paisajes impresionantes, sino también deleitarse con la gastronomía local. En este post, comparto mis experiencias culinarias en diferentes países y cómo la comida puede enriquecer tu viaje.",
        "autor": perfil_autor,
        "tags": ["Gastronomía", "Viajes"],
        "estado": estados_post[2]
    },
    {
        "id": 2,
        "titulo": "Explorando los Andes: Una aventura inolvidable",
        "contenido": "Los Andes son una cadena montañosa impresionante que atraviesa varios países de Sudamérica. En este post, comparto mi experiencia recorriendo los senderos más espectaculares y descubriendo la cultura local.",
        "autor": perfil_autor,
        "tags": ["Viajes", "Aventura", "Destinos"],
        "estado": estados_post[0]
    },
    {
        "id": 3,
        "titulo": "Fotografía de paisajes: Capturando la esencia de la naturaleza",
        "contenido": "La luz del amanecer transforma los paisajes de la Patagonia. Comparto consejos para elegir encuadres, aprovechar la luz natural y fotografiar montañas y lagos.",
        "autor": perfil_autor,
        "tags": ["Fotografía", "Naturaleza", "Turismo"],
        "estado": estados_post[1]
    },

    # Post sin contenido para probar la validación

    {
        "id": 4,
        "titulo": "Una nueva aventura por descubrir",
        "autor": perfil_autor,
        "tags": ["Viajes", "Aventura"],
        "estado": estados_post[1]
    }
]


