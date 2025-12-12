# api-final-yatube

RESTful API для социальной сети блогов Yatube.

## Описание

Yatube API предоставляет RESTful интерфейс для работы с социальной сетью блогов. API поддерживает:

- Создание, чтение, обновление и удаление постов
- Комментирование постов
- Подписки на других пользователей
- Управление группами (категориями) постов
- JWT аутентификацию

## Установка

### Требования

- Python 3.7+
- Django 3.2+
- Django REST Framework 3.12+
- Simple JWT для аутентификации
- SQLite (разработка) / PostgreSQL (продакшн)

### Шаги установки

1. Клонируйте репозиторий:
```bash
git clone <repository-url>
cd api-final-yatube
```

2. Создайте виртуальное окружение:
```bash
python -m venv venv
```

3. Активируйте виртуальное окружение:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Установите зависимости:
```bash
pip install -r requirements.txt
```

5. Выполните миграции:
```bash
cd yatube_api
python manage.py migrate
```

6. Запустите сервер разработки:
```bash
python manage.py runserver
```

API будет доступно по адресу: `http://127.0.0.1:8000/api/v1/`

## Примеры использования API

### Аутентификация

#### Получение JWT токена:
```bash
POST /api/v1/jwt/create/
Content-Type: application/json

{
    "username": "your_username",
    "password": "your_password"
}
```

Ответ:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### Использование токена в запросах:
```bash
Authorization: Bearer <your_access_token>
```

### Посты

#### Получить список постов:
```bash
GET /api/v1/posts/
```

#### Создать пост (требуется аутентификация):
```bash
POST /api/v1/posts/
Authorization: Bearer <token>
Content-Type: application/json

{
    "text": "Текст поста",
    "group": 1
}
{
  "id": 1,
  "text": "Обновленный текст",
  "author": {
    "id": 5,
    "username": "igor"
  },
{
    "group": 1,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-16T14:20:00Z"
    }
```

#### Обновить пост (только автор):
```bash
PATCH /api/v1/posts/1/
Authorization: Bearer <token>
Content-Type: application/json

{
    "text": "Обновленный текст"
}
```

### Комментарии

#### Получить комментарии к посту:
```bash
GET /api/v1/posts/1/comments/
```

#### Создать комментарий (требуется аутентификация):
```bash
POST /api/v1/posts/1/comments/
Authorization: Bearer <token>
Content-Type: application/json

{
    "text": "Текст комментария"
}
```

### Подписки

#### Получить список подписок (требуется аутентификация):
```bash
GET /api/v1/follow/
Authorization: Bearer <token>
```

#### Поиск подписок:
```bash
GET /api/v1/follow/?search=username
Authorization: Bearer <token>
```

#### Подписаться на пользователя (требуется аутентификация):
```bash
POST /api/v1/follow/
Authorization: Bearer <token>
Content-Type: application/json

{
    "following": "username"
}
```

### Группы

#### Получить список групп:
```bash
GET /api/v1/groups/
```

#### Получить информацию о группе:
```bash
GET /api/v1/groups/1/
```

## Права доступа

- **Неаутентифицированные пользователи**: имеют доступ только на чтение (GET запросы) ко всем эндпоинтам, кроме `/api/v1/follow/`
- **Эндпоинт `/api/v1/follow/`**: доступен только аутентифицированным пользователям (401 для неаутентифицированных)
- **Аутентифицированные пользователи**: могут создавать, изменять и удалять только свой контент (посты и комментарии)

## Документация

Интерактивная документация API доступна по адресу:
- ReDoc: `http://127.0.0.1:8000/redoc/`

## Выполнил проект

Ученик яндекс-практикума, Мостынец Никита Витальевич