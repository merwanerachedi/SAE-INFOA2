from fastapi import FastAPI

app = FastAPI(title="Tournois du campus")


@app.get("/health")
def verifier_sante() -> dict[str, str]:
    return {"status": "ok"}
