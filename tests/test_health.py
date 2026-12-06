from fastapi.testclient import TestClient

from app.main import app


def test_health_repond_200_avec_le_statut_ok() -> None:
    with TestClient(app) as client:
        reponse = client.get("/health")

    assert reponse.status_code == 200
    assert reponse.json() == {"status": "ok"}
