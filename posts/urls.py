from django.urls import path
from posts.views import inicio, acerca_de, lista_posts

urlpatterns = [
    path('', inicio, name='inicio'),
    path('acerca-de/', acerca_de, name='acerca_de'),
    path("posts/", lista_posts, name="lista_posts"),
]
