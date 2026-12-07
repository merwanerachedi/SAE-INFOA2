from fastapi import FastAPI

from app.routes.associations import routeur as routeur_associations
from app.routes.jeux import routeur as routeur_jeux
from app.routes.tournois import routeur as routeur_tournois

app = FastAPI(title="Tournois du campus")
app.include_router(routeur_associations)
app.include_router(routeur_jeux)
app.include_router(routeur_tournois)


@app.get("/health")
def verifier_sante() -> dict[str, str]:
    return {"status": "ok"}
