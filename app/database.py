import os
from collections.abc import Iterator
from functools import cache

from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    pass


@cache
def obtenir_moteur() -> Engine:
    return create_engine(os.environ["DATABASE_URL"], pool_pre_ping=True)


def obtenir_session() -> Iterator[Session]:
    with Session(obtenir_moteur()) as session:
        yield session
