from fastapi import FastAPI

from app.routes.associations import routeur as routeur_associations
from app.routes.jeux import routeur as routeur_jeux

app = FastAPI(title="Tournois du campus")
app.include_router(routeur_associations)
app.include_router(routeur_jeux)


@app.get("/health")
def verifier_sante() -> dict[str, str]:
    return {"status": "ok"}
