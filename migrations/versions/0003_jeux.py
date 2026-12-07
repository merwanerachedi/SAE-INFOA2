"""Cree la table des jeux proposes en tournoi."""

import sqlalchemy as sa
from alembic import op

revision: str = "0003_jeux"
down_revision: str | None = "0002_associations"
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    op.create_table(
        "jeux",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.Text(), nullable=False),
        sa.Column("genre", sa.Text(), nullable=False),
        sa.CheckConstraint("btrim(nom) <> ''", name="ck_jeux_nom_non_vide"),
        sa.CheckConstraint("btrim(genre) <> ''", name="ck_jeux_genre_non_vide"),
    )


def downgrade() -> None:
    op.drop_table("jeux")
