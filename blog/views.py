from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Post, Category, Comment, Like
from .forms import PostForm, CommentForm, CategoryForm


def post_list(request):
    posts = Post.objects.filter(published=True).select_related('author', 'category')
    categories = Category.objects.all()
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')

    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

    if category_slug:
        posts = posts.filter(category__slug=category_slug)

    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'categories': categories,
        'query': query,
        'active_category': category_slug,
    })


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, published=True)
    comments = post.comments.select_related('author').all()
    comment_form = CommentForm()
    user_liked = request.user.is_authenticated and post.likes.filter(user=request.user).exists()

    if request.method == 'POST' and request.user.is_authenticated:
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Коментар додано.')
            return redirect('blog:post_detail', slug=slug)

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'user_liked': user_liked,
    })


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, 'Пост створено.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm()
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Новий пост'})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.author != request.user and not request.user.is_staff:
        messages.error(request, 'Ви не маєте права редагувати цей пост.')
        return redirect('blog:post_detail', slug=slug)

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Пост оновлено.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, 'blog/post_form.html', {'form': form, 'post': post, 'title': 'Редагувати пост'})


@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.author != request.user and not request.user.is_staff:
        messages.error(request, 'Ви не маєте права видалити цей пост.')
        return redirect('blog:post_detail', slug=slug)

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Пост видалено.')
        return redirect('blog:post_list')
    return render(request, 'blog/post_confirm_delete.html', {'post': post})


@login_required
def post_like(request, slug):
    post = get_object_or_404(Post, slug=slug)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    return JsonResponse({'liked': liked, 'count': post.likes_count()})


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category, published=True).select_related('author')
    return render(request, 'blog/category_detail.html', {'category': category, 'posts': posts})


@login_required
def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if comment.author != request.user and not request.user.is_staff:
        messages.error(request, 'Ви не маєте права видалити цей коментар.')
        return redirect('blog:post_detail', slug=comment.post.slug)
    slug = comment.post.slug
    comment.delete()
    messages.success(request, 'Коментар видалено.')
    return redirect('blog:post_detail', slug=slug)
