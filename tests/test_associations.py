import pytest
from fastapi.testclient import TestClient


def test_association_creee_apparait_dans_la_liste(client: TestClient) -> None:
    creation = client.post("/associations", json={"nom": " Club du campus "})

    assert creation.status_code == 201
    association = creation.json()
    assert isinstance(association["id"], int)
    assert association["nom"] == "Club du campus"

    liste = client.get("/associations")

    assert liste.status_code == 200
    assert liste.json() == [association]


@pytest.mark.parametrize("nom", ["", "   "])
def test_ajout_refuse_un_nom_vide(client: TestClient, nom: str) -> None:
    creation = client.post("/associations", json={"nom": nom})

    assert creation.status_code == 422
    assert creation.json()["detail"][0]["loc"] == ["body", "nom"]
    assert client.get("/associations").json() == []
