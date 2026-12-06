import os

from alembic import context
from sqlalchemy import create_engine, pool

from app.models import Base


def migrer_hors_ligne() -> None:
    context.configure(
        url=os.environ["DATABASE_URL"],
        target_metadata=Base.metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def migrer_en_ligne() -> None:
    moteur = create_engine(os.environ["DATABASE_URL"], poolclass=pool.NullPool)
    try:
        with moteur.connect() as connexion:
            context.configure(connection=connexion, target_metadata=Base.metadata)
            with context.begin_transaction():
                context.run_migrations()
    finally:
        moteur.dispose()


if context.is_offline_mode():
    migrer_hors_ligne()
else:
    migrer_en_ligne()
