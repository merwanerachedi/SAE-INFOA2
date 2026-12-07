from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import obtenir_session
from app.models.jeux import Jeu
from app.schemas.jeux import JeuCreation, JeuLecture

routeur = APIRouter(prefix="/jeux", tags=["Jeux"])


@routeur.post("", response_model=JeuLecture, status_code=status.HTTP_201_CREATED)
def ajouter_jeu(
    donnees: JeuCreation, session: Annotated[Session, Depends(obtenir_session)]
) -> Jeu:
    jeu = Jeu(nom=donnees.nom, genre=donnees.genre)
    session.add(jeu)
    session.commit()
    session.refresh(jeu)
    return jeu


@routeur.get("", response_model=list[JeuLecture])
def lister_jeux(session: Annotated[Session, Depends(obtenir_session)]) -> list[Jeu]:
    return list(session.scalars(select(Jeu).order_by(Jeu.id)))
