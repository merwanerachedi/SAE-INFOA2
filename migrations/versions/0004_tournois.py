"""Cree la table des tournois et ses liens vers les associations et les jeux."""

import sqlalchemy as sa
from alembic import op

revision: str = "0004_tournois"
down_revision: str | None = "0003_jeux"
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    op.create_table(
        "tournois",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nom", sa.Text(), nullable=False),
        sa.Column("date_debut", sa.Date(), nullable=False),
        sa.Column("capacite", sa.Integer(), nullable=False),
        sa.Column("association_id", sa.Integer(), sa.ForeignKey("associations.id"), nullable=False),
        sa.Column("jeu_id", sa.Integer(), sa.ForeignKey("jeux.id"), nullable=False),
        sa.CheckConstraint("btrim(nom) <> ''", name="ck_tournois_nom_non_vide"),
        sa.CheckConstraint("capacite > 0", name="ck_tournois_capacite_positive"),
    )


def downgrade() -> None:
    op.drop_table("tournois")
