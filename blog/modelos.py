class Autor:
    def __init__(self, nombre, bio, email='', isActive=True, foto_perfil='', redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.email = email
        self.isActive = isActive
        self.foto_perfil = foto_perfil
        self.redes_sociales = redes_sociales if redes_sociales is not None else {}

    def a_diccionario(self):
        return {'nombre': self.nombre, 'bio': self.bio, 'email': self.email,
                'isActive': self.isActive, 'foto_perfil': self.foto_perfil,
                'redes_sociales': self.redes_sociales}


class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        return {'id': self.id, 'titulo': self.titulo, 'contenido': self.contenido,
                'autor': self.autor.a_diccionario(), 'tags': self.tags, 'estado': self.estado}


class Blog:
    def __init__(self, posts):
        self.posts = posts

    def listar_posts(self):
        return self.posts

    def buscar_por_titulo(self, termino):
        from blog.validaciones import validar_post
        resultados = []
        termino = termino.strip().lower()
        for post in self.posts:
            if termino and validar_post(post) and termino in post.titulo.lower():
                resultados.append(post)
        return resultados

    def filtrar_por_tag(self, tag):
        from blog.validaciones import validar_post
        resultados = []
        tag = tag.strip().lower()
        for post in self.posts:
            if tag and validar_post(post):
                for etiqueta in post.tags:
                    if tag == etiqueta.lower():
                        resultados.append(post)
                        break
        return resultados

    def crear_post(self, titulo, contenido, autor, tags, estado):
        from blog.validaciones import validar_post
        nuevo_id = 1
        for post in self.posts:
            if post.id >= nuevo_id:
                nuevo_id = post.id + 1
        nuevo = Post(nuevo_id, titulo, contenido, autor, tags, estado)
        if validar_post(nuevo):
            self.posts.append(nuevo)
            return True
        return False

    def validar_posts(self):
        from blog.validaciones import validar_post
        resultados = []
        for post in self.posts:
            resultados.append(validar_post(post))
        return resultados

    def obtener_etiquetas(self):
        etiquetas = set()
        for post in self.posts:
            if isinstance(post.tags, list):
                for tag in post.tags:
                    if isinstance(tag, str):
                        etiquetas.add(tag)
        return etiquetas
