# Ecommerce Backend API

FastAPI бэкенд для интернет-магазина электроники с полной системой аутентификации, управления товарами, категориями и отзывами.

## 🚀 Возможности

- **Аутентификация JWT** - безопасный вход и регистрация
- **Управление пользователями** - роли: администратор, поставщик, покупатель
- **CRUD товаров** - полное управление продуктами
- **Система категорий** - иерархические категории товаров
- **Отзывы и рейтинги** - система оценок и комментариев
- **Админ-панель** - управление контентом и пользователями
- **PostgreSQL** - надежное хранение данных
- **Асинхронность** - высокопроизводительный API

## 🛠 Технологии

- **Python 3.8+**
- **FastAPI** - современный веб-фреймворк
- **SQLAlchemy** - ORM для работы с базой данных
- **PostgreSQL** - реляционная база данных
- **Alembic** - миграции базы данных
- **JWT** - аутентификация
- **Uvicorn** - ASGI сервер
- **Pydantic** - валидация данных

## 📦 Установка

### 1. Клонирование репозитория

```bash
git clone <your-repo-url>
cd fastapi_ecommerce-master
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка базы данных

Создайте базу данных PostgreSQL и настройте подключение в `app/backend/db.py`:

```python
# Пример настроек подключения
DATABASE_URL = "postgresql+asyncpg://username:password@localhost:5432/ecommerce"
```

### 5. Настройка переменных окружения

Создайте файл `.env` в корневой папке:

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/ecommerce
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 6. Применение миграций

```bash
alembic upgrade head
```

Или создайте таблицы автоматически (для разработки):

```bash
python -c "
from app.backend.db import engine
from app.models import Base
import asyncio

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

asyncio.run(create_tables())
print('Таблицы созданы')
"
```

### 7. Запуск сервера

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Сервер будет доступен по адресу: http://localhost:8000

## 📚 API Документация

После запуска сервера доступны:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **API Health**: http://localhost:8000/api/health

## 🗂 Структура проекта

```
fastapi_ecommerce-master/
├── app/
│   ├── main.py                 # Основное приложение
│   ├── __init__.py
│   ├── backend/
│   │   ├── db.py              # Настройки базы данных
│   │   ├── db_depends.py      # Зависимости БД
│   │   └── __init__.py
│   ├── models/                # Модели данных
│   │   ├── user.py           # Модель пользователя
│   │   ├── category.py       # Модель категории
│   │   ├── products.py       # Модель товара
│   │   ├── reviews.py        # Модель отзывов
│   │   └── __init__.py
│   ├── routers/              # Маршруты API
│   │   ├── auth.py          # Аутентификация
│   │   ├── category.py      # Категории
│   │   ├── permission.py    # Права доступа
│   │   ├── products.py      # Товары
│   │   ├── reviews.py       # Отзывы
│   │   └── __init__.py
│   ├── schemas/             # Pydantic схемы
│   │   ├── __init__.py
│   │   └── schemas.py      # Схемы данных
│   
├── migrations/             # Миграции Alembic
├── requirements.txt       # Зависимости
└── README.md
```

## 🔐 API Endpoints

### Аутентификация

- `POST /api/auth/` - Регистрация пользователя
- `POST /api/auth/token` - Получение JWT токена
- `GET /api/auth/read_current_user` - Информация о текущем пользователе

### Пользователи

- `PATCH /api/permission/` - Изменение прав пользователя (только админ)
- `DELETE /api/permission/delete` - Удаление/активация пользователя (только админ)

### Категории

- `GET /api/category/all_categories` - Все категории
- `POST /api/category/create` - Создание категории (только админ)
- `PUT /api/category/update_category` - Обновление категории (только админ)
- `DELETE /api/category/delete` - Удаление категории (только админ)

### Товары

- `GET /api/products/` - Все товары
- `GET /api/products/{category_slug}` - Товары по категории
- `GET /api/products/detail/{product_slug}` - Детали товара
- `POST /api/products/create` - Создание товара (поставщик/админ)
- `PUT /api/products/detail/{product_slug}` - Обновление товара
- `DELETE /api/products/delete` - Удаление товара

### Отзывы

- `GET /api/reviews/all_reviews` - Все отзывы
- `GET /api/reviews/products_reviews/{product_id}` - Отзывы товара
- `POST /api/reviews/add_review/{product_id}` - Добавление отзыва
- `DELETE /api/reviews/delete_review/{review_id}` - Удаление отзыва (админ)

## 👥 Роли пользователей

### 1. Покупатель (Customer)
- Просмотр товаров и категорий
- Добавление отзывов и оценок
- Работа с корзиной (в разработке)

### 2. Поставщик (Supplier)
- Все возможности покупателя
- Создание и редактирование своих товаров

### 3. Администратор (Admin)
- Полный доступ ко всем функциям
- Управление пользователями
- Управление категориями
- Модерация контента

## 🐛 Разработка

### Запуск в режиме разработки

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Тестирование

```bash
# Запуск тестов
pytest

# С покрытием кода
pytest --cov=app
```

### Миграции базы данных

```bash
# Создание новой миграции
alembic revision --autogenerate -m "description"

# Применение миграций
alembic upgrade head

# Откат миграции
alembic downgrade -1
```

## 🚀 Production развертывание

### 1. Настройка PostgreSQL

```bash
# Создание базы данных
createdb ecommerce

# Создание пользователя
createuser -P ecommerce_user
```

### 2. Docker развертывание

```dockerfile
# Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. Environment variables

```env
DATABASE_URL=postgresql+asyncpg://user:pass@db:5432/ecommerce
SECRET_KEY=your-production-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ENVIRONMENT=production
```

## 🤝 Contributing

1. Форкните репозиторий
2. Создайте feature branch: `git checkout -b feature/amazing-feature`
3. Сделайте коммит: `git commit -m 'Add amazing feature'`
4. Запушьте ветку: `git push origin feature/amazing-feature`
5. Создайте Pull Request

## 📝 Лицензия

Этот проект лицензирован under the MIT License - see the [LICENSE.md](LICENSE.md) file for details.

## 🆘 Поддержка

Если у вас возникли проблемы:

1. Проверьте документацию API в `/docs`
2. Убедитесь, что база данных запущена и доступна
3. Проверьте настройки подключения к БД
4. Посмотрите логи сервера для диагностики ошибок

Для быстрой помощи создайте issue в репозитории проекта.

---

**Примечание**: Этот бэкенд предназначен для образовательных целей. Для production использования рекомендуется добавить дополнительные меры безопасности, валидацию данных и мониторинг.