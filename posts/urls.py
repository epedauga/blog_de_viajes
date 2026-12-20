from django.urls import path
from posts.views import inicio, acerca_de, lista_posts, detalle_post, crear_post, editar_post, eliminar_post

urlpatterns = [
    path('', inicio, name='inicio'),
    path('acerca-de/', acerca_de, name='acerca_de'),
    path("posts/", lista_posts, name="lista_posts"),
    path('posts/crear/', crear_post, name='crear_post'),
    path('posts/<int:post_id>/', detalle_post, name='detalle_post'),
    path('posts/<int:post_id>/editar/', editar_post, name='editar_post'),
    path('posts/<int:post_id>/eliminar/', eliminar_post, name='eliminar_post'),
]
