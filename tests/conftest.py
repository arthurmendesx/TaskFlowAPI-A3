import os

import pytest
from fastapi.testclient import TestClient

BANCO_TESTE = "./test_taskflow.db"
os.environ["DATABASE_URL"] = f"sqlite:///{BANCO_TESTE}"

from app.database import Base, engine, init_db  # noqa: E402
from app.main import app  # noqa: E402


@pytest.fixture()
def client():
    init_db()
    with TestClient(app, raise_server_exceptions=False) as cliente:
        yield cliente
    Base.metadata.drop_all(bind=engine)


def pytest_sessionfinish(session, exitstatus):
    if os.path.exists(BANCO_TESTE):
        engine.dispose()
        os.remove(BANCO_TESTE)
