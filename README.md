# Organization Catalog API

Стек: FastAPI + SQLAlchemy 2.0 + Alembic + PostgreSQL + Docker.

## Быстрый старт

```bash
cp .env.example .env
docker compose up --build
```

Документация:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

Авторизация: добавляй заголовок `X-API-Key: secret123` (или свой из .env).

## Основные эндпоинты

- `GET /buildings` — список зданий (limit/offset)
- `GET /buildings/{id}/organizations` — организации в здании
- `GET /organizations/{id}` — карточка организации
- `GET /organizations` — фильтры:
  - `building_id=`
  - `activity_id=` или `activity_name=` (с учетом всех подкатегорий)
  - `q=` — поиск по названию (ILIKE)
  - `near_lat=, near_lon=, radius_km=` — в радиусе (Haversine)
  - `bbox_lat1=, bbox_lon1=, bbox_lat2=, bbox_lon2=` — прямоугольник
  - `limit, offset`
- `GET /activities` — плоский список
- `GET /activities/{id}/organizations?deep=true` — организации по виду деятельности (+поддерево)

## Ограничение глубины дерева (<= 3 уровня)
При создании новых видов деятельности валидируй глубину на уровне приложения (в демо-задании запись создается руками/сидом).

## Миграции
```bash
alembic upgrade head
```

## Локальный запуск без Docker
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # поправь DATABASE_URL при необходимости
alembic upgrade head
uvicorn app.main:app --reload
```

## Тестовые данные
При старте контейнера/приложения (если `SEED_ON_STARTUP=true`) засыпается:
- активности: Еда -> Молочная/Мясная; Автомобили -> Легковые(Запчасти, Аксессуары)/Грузовые
- несколько зданий и организаций с телефонами.
