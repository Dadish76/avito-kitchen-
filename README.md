# avito-kitchen

MVP backend для сервиса доставки еды Авито.Кухня. Реализует API для заведений и клиентской части, а также пример сервиса заведения.

## Стек

- Python 3.10+
- FastAPI
- Pydantic

В планах: PostgreSQL, SQLAlchemy, Alembic, Docker Compose.

## Запуск
Создать виртуальное окружение:

Для MacOS/Linux
```bash
python -m venv venv
source venv/bin/activate
```
Для Windows
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Локальный запуск:

```bash
pip install "fastapi[standard]"
pip install uvicorn
uvicorn main:app --reload