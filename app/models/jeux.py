from sqlalchemy import CheckConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Jeu(Base):
    __tablename__ = "jeux"
    __table_args__ = (
        CheckConstraint("btrim(nom) <> ''", name="ck_jeux_nom_non_vide"),
        CheckConstraint("btrim(genre) <> ''", name="ck_jeux_genre_non_vide"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(Text)
    genre: Mapped[str] = mapped_column(Text)
