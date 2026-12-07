"""Cree la table des associations organisatrices."""

import sqlalchemy as sa
from alembic import op

revision: str = "0002_associations"
down_revision: str | None = "0001"
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    op.create_table(
        "associations",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.Text(), nullable=False),
        sa.CheckConstraint("btrim(nom) <> ''", name="ck_associations_nom_non_vide"),
    )


def downgrade() -> None:
    op.drop_table("associations")
