from datetime import date

from sqlalchemy import CheckConstraint, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Tournoi(Base):
    __tablename__ = "tournois"
    __table_args__ = (
        CheckConstraint("btrim(nom) <> ''", name="ck_tournois_nom_non_vide"),
        CheckConstraint("capacite > 0", name="ck_tournois_capacite_positive"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(Text)
    date_debut: Mapped[date]
    capacite: Mapped[int]
    association_id: Mapped[int] = mapped_column(ForeignKey("associations.id"))
    jeu_id: Mapped[int] = mapped_column(ForeignKey("jeux.id"))
