from __future__ import annotations

from pathlib import Path

import pytest
import pytest_asyncio
from alembic import command
from alembic.config import Config
from faker import Faker
from httpx import ASGITransport, AsyncClient

from app.main import app
from app.store import reset_user_store


@pytest.fixture(scope="session", autouse=True)
def apply_database_migrations() -> None:
    db_path = Path("app.db")
    if db_path.exists():
        db_path.unlink()

    command.upgrade(Config("alembic.ini"), "head")


@pytest.fixture()
def fake() -> Faker:
    return Faker()


@pytest.fixture(autouse=True)
def clean_user_store() -> None:
    reset_user_store()
    yield
    reset_user_store()


@pytest_asyncio.fixture()
async def client() -> AsyncClient:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as async_client:
        yield async_client