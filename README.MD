# API для Чатов и Сообщений

## ✨ Описание проекта
Это REST API для работы с чатами и сообщениями, реализованное с использованием FastAPI, SQLAlchemy 2.0, PostgreSQL и Docker. API включает создание, получение, удаление чатов, добавление сообщений и получение последних N сообщений в чате, а также полноценную валидацию данных.

---

## 🔧 Основные функции
| Метод | Эндпоинт | Описание |
|---------|---------------------------|--------------------------------------------------|
| POST    | /chats/                  | Создать чат |
| POST    | /chats/{id}/messages/    | Добавить сообщение в чат |
| GET     | /chats/{id}              | Получить чат с последними N сообщениями |
| DELETE  | /chats/{id}              | Удалить чат и все связанные сообщения |

## 📝 Валидация данных
- `title`: строка длиной 1–200 символов, пробелы по краям автоматически обрезаются.
- `text`: строка длиной 1–5000 символов, пробелы по краям автоматически обрезаются.

## 🚨 Обработка ошибок
- 404 — если запрошенного ресурса не существует.
- 422 — ошибки валидации входных данных.
- 500 — внутренние ошибки сервера.

---

## 🚀 Быстрый запуск

1. **Клонировать репозиторий:**
```bash
git clone <your-repo-url>
cd my_project
Настроить виртуальное окружение (опционально):
bash

# Создайте виртуальное окружение
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
Настроить переменные окружения:
bash

cp .env.template .env
И заполните файл .env следующими данными:

env

DB=postgresql+asyncpg://postgres:password@localhost:5432/chat_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_DB=chat_db
Запустить контейнеры:
bash

docker compose up -d --build
После запуска API будет доступен по адресу:
http://localhost:8000 и документация Swagger:
http://localhost:8000/docs

🏗️ Структура проекта

my_project/
├── app/                    # Основной код приложения
│   ├── __init__.py
│   ├── main.py             # Точка входа
│   ├── dependencies.py     # Зависимости, например инициализация БД
│   ├── config.py           # Настройки
│   └── routers/            # Маршруты API
│       └── chats.py        # API маршруты для чатов
├── core/                   # Бизнес-логика и модели
│   ├── models/             # SQLAlchemy модели
│   ├── schemas/            # Pydantic схемы
│   └── crud/               # CRUD операции
├── alembic/                # Миграции базы данных
├── tests/                  # Тесты с использованием pytest
├── docker-compose.yml
├── Dockerfile
└── README.md
📖 Примеры запросов
Создать чат:

bash

curl -X POST "http://localhost:8000/chats/" \
  -H "Content-Type: application/json" \
  -d '{"title": "Мой чат"}'
Добавить сообщение:

bash

curl -X POST "http://localhost:8000/chats/1/messages/" \
  -H "Content-Type: application/json" \
  -d '{"text": "Привет!"}'
Получить чат с последними 20 сообщениями:

bash

curl -X GET "http://localhost:8000/chats/1"
Удалить чат (и все сообщения):

bash

curl -X DELETE "http://localhost:8000/chats/1"
🎯 Тестирование
Тесты покрывают:

Создание, чтение, удаление чатов
Валидацию полей title и text
Каскадное удаление сообщений
Обработку ошибок для несуществующих объектов
Запуск тестов:

bash

pytest