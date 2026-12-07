from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints

TexteNonVide = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class JeuCreation(BaseModel):
    nom: TexteNonVide
    genre: TexteNonVide


class JeuLecture(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    genre: str
