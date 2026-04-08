# WordMaster - веб-приложение для изучения английских слов

WordMaster — это MVP веб-приложения для запоминания английских слов методом карточек с интервальными повторениями. Пользователи могут выбирать интересы, тренироваться на карточках и отслеживать прогресс.
Стек технологий
- Python 3.10+
- Django 6.0
- SQLite (разработка) / PostgreSQL (опционально)
- HTML/CSS + Bootstrap Icons
- Развёрнуто на PythonAnywhere

Установка и запуск (локально)
Клонируйте репозиторий:
```bash
git clone https://github.com/elivlikswer/website-wordmaster.git
cd website-wordmaster
```

Создайте виртуальное окружение:
  ```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

Установите зависимости:
```bash
pip install -r requirements.txt
```

Создайте файл .env в корне проекта со следующим содержимым:

```text
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
ADMIN_URL=admin/
```
(Для продакшена используйте свои значения и установите DEBUG=False)

Выполните миграции:
```bash
python manage.py migrate
```

Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

Запустите сервер разработки:
```bash
python manage.py runserver
```

Приложение будет доступно по адресу http://127.0.0.1:8000.
### Основные функции

- Регистрация и аутентификация пользователей

- Выбор интересов (IT, Music, Travel, Business и др.)

- Просмотр тематических коллекций (фильтрация по интересам)

- Тренировка с карточками: показ слова, перевод, кнопки «Знаю» / «Не знаю»

- Сохранение прогресса изучения

- Личный профиль со статистикой

- Административная панель (по кастомному URL)

### Структура проекта

users/ – аутентификация и профили

word_collections/ – модели и представления коллекций

word_cards/ – модели карточек, интересов, прогресса

templates/ – базовый шаблон и страницы

static/ – CSS, JS, иконки

.env – переменные окружения (не в репозитории)

Переменные окружения (.env)
Переменная	Описание
DJANGO_SECRET_KEY	Секретный ключ Django
DEBUG	Режим отладки (True/False)
ALLOWED_HOSTS	Список разрешённых хостов через запятую
ADMIN_URL	Путь к административной панели (например, my-secret-admin/)
Деплой

Проект размещён на PythonAnywhere. Для повторного деплоя:

Скопируйте код на сервер

Настройте виртуальное окружение и установите зависимости

Выполните миграции и collectstatic

Настройте WSGI и статические файлы в панели PythonAnywhere

### Лицензия
MIT.
