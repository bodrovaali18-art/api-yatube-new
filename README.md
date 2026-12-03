# api-yatube-new
api-yatube-new
API для проекта Yatube
Описание проекта

Yatube API — REST API для социальной сети Yatube.

Для работы с API используется Django REST Framework.

Технологии
Python
Django
Django REST Framework
SQLite
Pytest
Как запустить проект
1. Клонировать репозиторий
bash
git clone https://github.com/bodrovaali18-art/api-yatube-new.git


Перейти в папку проекта:

bash
cd api-yatube-new

2. Создать и активировать виртуальное окружение
bash
python3 -m venv venv


Для macOS и Linux:

bash
source venv/bin/activate

3. Установить зависимости
bash
python3 -m pip install -r requirements.txt

4. Перейти в папку с Django-проектом
bash
cd yatube_api

5. Выполнить миграции
bash
python3 manage.py migrate

6. Запустить сервер
bash
python3 manage.py runserver


API будет доступно по адресу:

http://127.0.0.1:8000/

Авторизация

Для получения токена необходимо отправить POST-запрос:

/api/v1/api-token-auth/

Пример запроса:

json
{
    "username": "ваш_username",
    "password": "ваш_password"
}


Пример ответа:

json
{
    "token": "ваш_токен"
}


Для авторизации в последующих запросах необходимо передавать заголовок:

text
Authorization: Token ваш_токен

Примеры запросов к API
Получение списка публикаций

GET /api/v1/posts/

Пример ответа:

json
[
    {
        "id": 1,
        "text": "Моя первая публикация",
        "author": "username",
        "image": null,
        "group": null,
        "pub_date": "2026-01-15T12:00:00Z"
    }
]

Создание публикации

POST /api/v1/posts/

Пример запроса:

json
{
    "text": "Новая публикация",
    "group": 1
}

Получение списка сообществ

GET /api/v1/groups/

Получение комментариев к публикации

GET /api/v1/posts/1/comments/

Создание комментария

POST /api/v1/posts/1/comments/

Пример запроса:

json
{
    "text": "Отличная публикация!"
}

Тестирование

Для запуска автоматических тестов из корневой папки проекта выполните:

bash
python3 -m pytest


Для проверки качества кода:

bash
flake8

Автор

Автор проекта: [Бодрова Алина]