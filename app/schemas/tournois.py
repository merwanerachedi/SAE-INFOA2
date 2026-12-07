from datetime import date
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints


class TournoiCreation(BaseModel):
    nom: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
    date_debut: date
    capacite: Annotated[int, Field(strict=True, gt=0, le=2_147_483_647)]
    association_id: int
    jeu_id: int


class TournoiLecture(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    date_debut: date
    capacite: int
    association_id: int
    jeu_id: int
