from django.shortcuts import render, redirect, get_object_or_404
from .forms import PostForm
from .models import Post


def inicio(request):
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    return render(request, 'posts/inicio.html', {'posts': posts})


def acerca_de(request):
    return render(request, 'posts/acerca.html')


def lista_posts(request):
    posts = Post.objects.all().order_by("-fecha_creacion")
    return render(request, 'posts/lista_posts.html', {'posts': posts})


def detalle_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return render(request, 'posts/detalle_post.html', {'post': post})


def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            return redirect('detalle_post', post_id=post.id)
    else:
        form = PostForm()
    return render(request, 'posts/post_form.html', {'form': form, 'accion': 'Crear publicación'})


def editar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('detalle_post', post_id=post.id)
    else:
        form = PostForm(instance=post)
    return render(request, 'posts/post_form.html', {'form': form, 'accion': 'Editar publicación'})


def eliminar_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == 'POST':
        post.delete()
        return redirect('lista_posts')
    return render(request, 'posts/post_confirm_delete.html', {'post': post})
