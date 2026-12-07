from sqlalchemy import CheckConstraint, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Association(Base):
    __tablename__ = "associations"
    __table_args__ = (
        CheckConstraint("btrim(nom) <> ''", name="ck_associations_nom_non_vide"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(Text)
