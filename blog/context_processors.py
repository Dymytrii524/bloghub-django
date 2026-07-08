from .models import Category, Post


def global_context(request):
    return {
        'nav_categories': Category.objects.order_by('name'),
        'recent_posts': Post.objects.filter(published=True).select_related('author')[:5],
        'total_posts': Post.objects.filter(published=True).count(),
    }
