import os
from collections.abc import Iterator

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from app.database import obtenir_session
from app.main import app


@pytest.fixture(scope="session")
def moteur_test() -> Iterator[Engine]:
    url = make_url(os.environ["TEST_DATABASE_URL"])
    url_dev = make_url(os.environ["DATABASE_URL"])
    if (
        url.get_backend_name() != "postgresql"
        or not url.database
        or not url.database.endswith("_test")
        or url.database == url_dev.database
    ):
        raise ValueError("Les tests exigent une base PostgreSQL distincte suffixee _test")

    ancienne_url = os.environ["DATABASE_URL"]
    try:
        os.environ["DATABASE_URL"] = url.render_as_string(hide_password=False)
        command.upgrade(Config("alembic.ini"), "head")
    finally:
        os.environ["DATABASE_URL"] = ancienne_url

    moteur = create_engine(url)
    try:
        yield moteur
    finally:
        moteur.dispose()


@pytest.fixture
def session(moteur_test: Engine) -> Iterator[Session]:
    with moteur_test.connect() as connexion:
        transaction = connexion.begin()
        try:
            with Session(bind=connexion, join_transaction_mode="create_savepoint") as session:
                yield session
        finally:
            transaction.rollback()


@pytest.fixture
def client(session: Session) -> Iterator[TestClient]:
    def session_test() -> Iterator[Session]:
        yield session

    app.dependency_overrides[obtenir_session] = session_test
    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.pop(obtenir_session, None)
