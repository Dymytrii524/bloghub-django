"""Usage: python manage.py seed"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Post


class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        # Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@bloghub.local', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin123'))

        # Categories
        categories_data = [
            ('Технології', 'Новини та статті про технології'),
            ('Наука', 'Наукові відкриття та дослідження'),
            ('Культура', 'Мистецтво, музика, кіно'),
            ('Спорт', 'Спортивні події та аналітика'),
        ]
        categories = {}
        for name, desc in categories_data:
            cat, created = Category.objects.get_or_create(name=name, defaults={'description': desc})
            categories[name] = cat
            if created:
                self.stdout.write(f'  Category: {name}')

        # Sample posts
        author = User.objects.filter(is_superuser=True).first()
        posts_data = [
            ('Вступ до Django', 'Технології', 'Django — це потужний веб-фреймворк на Python...'),
            ('Чому Python популярний', 'Технології', 'Python займає топові позиції у рейтингах мов програмування...'),
            ('Відкриття у квантовій фізиці', 'Наука', 'Вчені зробили прорив у дослідженні квантових обчислень...'),
        ]
        for title, cat_name, content in posts_data:
            if not Post.objects.filter(title=title).exists():
                Post.objects.create(
                    title=title,
                    content=content,
                    author=author,
                    category=categories.get(cat_name),
                    published=True,
                )
                self.stdout.write(f'  Post: {title}')

        self.stdout.write(self.style.SUCCESS('Seed complete.'))
