# BlogHub — Блог платформа на Django

Повноцінна блог-платформа з реєстрацією, авторизацією, CRUD-функціоналом для постів, коментарями та лайками.

## Технології

- **Backend:** Django 6.x (ORM, шаблони, маршрути)
- **База даних:** SQLite (готовий до переключення на PostgreSQL)
- **Frontend:** Bootstrap 5.3 + Bootstrap Icons
- **Мова:** Python 3.12+

## Функціонал

- Реєстрація та авторизація (Login / Logout)
- Публікація постів (Create / Read / Update / Delete)
- Категорії для постів
- Коментарі під постами
- Лайки (AJAX, без перезавантаження сторінки)
- Профіль користувача з аватаром
- Пошук по заголовку та змісту
- Фільтрація за категоріями
- Адмін панель (`/admin/`)

## Структура проекту

```
Django/
├── blogproject/        # Налаштування Django
│   ├── settings.py
│   └── urls.py
├── blog/               # Застосунок блогу
│   ├── models.py       # Post, Category, Comment, Like
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── templates/blog/
├── accounts/           # Автентифікація
│   ├── models.py       # Profile
│   ├── views.py
│   ├── forms.py
│   └── templates/accounts/
├── templates/
│   └── base.html       # Базовий шаблон
├── static/css/
│   └── style.css
├── manage.py
└── requirements.txt
```

## Запуск проекту

### 1. Встановлення залежностей

```bash
pip install -r requirements.txt
```

### 2. Міграції бази даних

```bash
python manage.py migrate
```

### 3. Створення адміністратора

```bash
python create_superuser.py
# або
python manage.py createsuperuser
```

Дані за замовчуванням: `admin` / `admin123`

### 4. Запуск сервера

```bash
python manage.py runserver
```

Відкрийте браузер: [http://127.0.0.1:8000](http://127.0.0.1:8000)

Адмін панель: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Ролі в команді

| Роль | Завдання |
|------|----------|
| Backend Developer | `blog/views.py`, `accounts/views.py`, `blog/models.py` |
| Frontend Developer | `templates/`, `static/css/style.css` |
| Database Designer | `blog/models.py`, `accounts/models.py`, міграції |
| Project Manager | Git, розподіл задач, GitHub Issues |
| QA | Тестування, документація |

## Git-гілки (рекомендована структура)

```
main           → стабільна версія
dev            → розробка
feature/auth   → авторизація
feature/posts  → CRUD постів
feature/ui     → фронтенд
```
