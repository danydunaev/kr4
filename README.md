# FastAPI + Alembic demo

This repository contains a small FastAPI application that demonstrates:

- SQLAlchemy models and Alembic migrations for a `Product` table.
- Custom FastAPI exception handlers and validation error formatting.
- Async API tests with `pytest`, `pytest-asyncio`, `httpx.AsyncClient`, and `ASGITransport`.

## Installation

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy the environment example if you want to override the database URL:

```bash
cp .env.example .env
```

## Run the application

Activate the virtual environment first, then apply the migrations and start the app:

```bash
source .venv/bin/activate
```

Then run:

```bash
alembic upgrade head
uvicorn app.main:app --reload
```

If you prefer not to activate the environment, use the bundled executables directly:

```bash
.venv/bin/alembic upgrade head
.venv/bin/uvicorn app.main:app --reload
```

Or run the helper script:

```bash
sh run.sh
```

Open the interactive docs at `/docs`.

## Database migration flow

The repository includes two Alembic revisions:

1. Initial migration creates the `product` table with `id`, `title`, `price`, and `count`.
2. The second migration adds the required `description` column.

To reproduce the migration steps manually:

```bash
alembic upgrade 0001_initial_product_table
python scripts/seed_products.py
alembic upgrade head
```

The seed script inserts two demo rows after the first migration.

## Main checks

Useful commands for verifying the project:

```bash
pytest -q
pytest tests/test_app.py -q
```

The test suite covers:

- Async CRUD scenarios for the in-memory user store.
- Custom exception handlers.
- Validation error formatting.

## Example API checks

After starting the server, you can check the main flows with requests such as:

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H 'Content-Type: application/json' \
  -d '{"username":"alice","age":27}'

curl http://127.0.0.1:8000/errors/resource/999
```