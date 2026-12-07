from fastapi import FastAPI

from app.routes.associations import routeur as routeur_associations

app = FastAPI(title="Tournois du campus")
app.include_router(routeur_associations)


@app.get("/health")
def verifier_sante() -> dict[str, str]:
    return {"status": "ok"}
