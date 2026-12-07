from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints


class AssociationCreation(BaseModel):
    nom: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class AssociationLecture(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
