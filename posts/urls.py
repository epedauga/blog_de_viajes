from django.urls import path
from posts.views import inicio, acerca_de

urlpatterns = [
    path('', inicio, name='inicio'),
    path('acerca-de/', acerca_de, name='acerca_de'),
]
