# Django Tree Menu App

Этот проект реализует древовидное меню для Django приложений. Меню хранится в базе данных, редактируется через админку и отображается с помощью template tag.

## Требования

- Python 3.8+
- Django 5.2+

## Установка

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/dikend1/project.git
   cd project/menu_project
   ```

2. Создайте виртуальное окружение:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # На Windows: venv\Scripts\activate
   ```

3. Установите зависимости:
   ```bash
   pip install django
   ```

4. Примените миграции:
   ```bash
   python manage.py migrate
   ```

5. Создайте суперпользователя:
   ```bash
   python manage.py createsuperuser
   ```

6. Запустите сервер:
   ```bash
   python manage.py runserver
   ```

## Использование

### Добавление меню через админку

1. Зайдите в админку: `http://127.0.0.1:8000/admin/`
2. Создайте меню (Menu) с названием, например "main_menu".
3. Добавьте пункты меню (MenuItem):
   - Корневые пункты: оставьте "Parent" пустым.
   - Дети: выберите родителя по ID.
   - Укажите URL: либо явный (например, "/about/"), либо named URL (например, "home").

### Отображение меню в шаблоне

В любом шаблоне добавьте:
```html
{% load draw_menu %}
{% draw_menu 'main_menu' %}
```

Меню автоматически:
- Определяет активный пункт по текущему URL.
- Развертывает все пункты над активным и первый уровень детей активного.
- Использует всего 1 запрос к БД.

### Примеры страниц

- Главная: `http://127.0.0.1:8000/`
- О нас: `http://127.0.0.1:8000/about/`
- Контакты: `http://127.0.0.1:8000/contacts/`
- Команда: `http://127.0.0.1:8000/about/team/`

## Структура проекта

```
menu_project/
├── menu/  # Django app для меню
│   ├── models.py  # Модели Menu и MenuItem
│   ├── admin.py  # Админка
│   ├── templatetags/draw_menu.py  # Template tag
│   └── templates/menu/  # Шаблоны
├── menu_project/  # Настройки проекта
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py
└── db.sqlite3
```

## Модели

- **Menu**: Название меню.
- **MenuItem**: Пункт меню с полями name, url, name_url, parent, menu.

## API

### Template Tag: draw_menu

```django
{% draw_menu 'menu_name' %}
```

- `menu_name`: Название меню (строка).
- Возвращает HTML дерево меню.

## Соответствие требованиям

- ✅ Реализовано через template tag.
- ✅ Развертывание: родители активного + дети активного.
- ✅ Хранится в БД.
- ✅ Редактируется в админке Django.
- ✅ Активный пункт по URL.
- ✅ Несколько меню по названию.
- ✅ URL: явный или named.
- ✅ 1 запрос к БД на меню.
- ✅ Только Django и стандартная библиотека Python.

## Лицензия

MIT License.
