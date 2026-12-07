from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import obtenir_session
from app.models.associations import Association
from app.models.jeux import Jeu
from app.models.tournois import Tournoi
from app.schemas.tournois import TournoiCreation, TournoiLecture

routeur = APIRouter(prefix="/tournois", tags=["Tournois"])


@routeur.post("", response_model=TournoiLecture, status_code=status.HTTP_201_CREATED)
def ajouter_tournoi(
    donnees: TournoiCreation, session: Annotated[Session, Depends(obtenir_session)]
) -> Tournoi:
    if session.get(Association, donnees.association_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Association introuvable")
    if session.get(Jeu, donnees.jeu_id) is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Jeu introuvable")

    tournoi = Tournoi(**donnees.model_dump())
    session.add(tournoi)
    session.commit()
    session.refresh(tournoi)
    return tournoi


@routeur.get("/{tournoi_id}", response_model=TournoiLecture)
def consulter_tournoi(
    tournoi_id: int, session: Annotated[Session, Depends(obtenir_session)]
) -> Tournoi:
    tournoi = session.get(Tournoi, tournoi_id)
    if tournoi is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Tournoi introuvable")
    return tournoi
