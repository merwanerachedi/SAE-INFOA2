from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import obtenir_session
from app.models.associations import Association
from app.schemas.associations import AssociationCreation, AssociationLecture

routeur = APIRouter(prefix="/associations", tags=["Associations"])


@routeur.post("", response_model=AssociationLecture, status_code=status.HTTP_201_CREATED)
def ajouter_association(
    donnees: AssociationCreation, session: Annotated[Session, Depends(obtenir_session)]
) -> Association:
    association = Association(nom=donnees.nom)
    session.add(association)
    session.commit()
    session.refresh(association)
    return association


@routeur.get("", response_model=list[AssociationLecture])
def lister_associations(session: Annotated[Session, Depends(obtenir_session)]) -> list[Association]:
    return list(session.scalars(select(Association).order_by(Association.id)))
