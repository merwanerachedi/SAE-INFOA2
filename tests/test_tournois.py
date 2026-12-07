import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def donnees_tournoi(client: TestClient) -> dict[str, int | str]:
    association = client.post("/associations", json={"nom": "Club du campus"})
    jeu = client.post("/jeux", json={"nom": "Tekken 8", "genre": "Combat"})
    assert association.status_code == 201
    assert jeu.status_code == 201
    return {
        "nom": "Tournoi du campus",
        "date_debut": "2027-01-15",
        "capacite": 8,
        "association_id": association.json()["id"],
        "jeu_id": jeu.json()["id"],
    }


def test_tournoi_cree_est_consultable(
    client: TestClient, donnees_tournoi: dict[str, int | str]
) -> None:
    creation = client.post("/tournois", json=donnees_tournoi)

    assert creation.status_code == 201
    tournoi_id = creation.json()["id"]
    assert isinstance(tournoi_id, int)
    attendu = {"id": tournoi_id, **donnees_tournoi}
    assert creation.json() == attendu

    lecture = client.get(f"/tournois/{tournoi_id}")

    assert lecture.status_code == 200
    assert lecture.json() == attendu


def test_creation_refuse_une_capacite_nulle(
    client: TestClient, donnees_tournoi: dict[str, int | str]
) -> None:
    donnees_tournoi["capacite"] = 0

    creation = client.post("/tournois", json=donnees_tournoi)

    assert creation.status_code == 422
    assert creation.json()["detail"][0]["loc"] == ["body", "capacite"]


@pytest.mark.parametrize(
    ("champ", "detail"),
    [("association_id", "Association introuvable"), ("jeu_id", "Jeu introuvable")],
)
def test_creation_refuse_une_association_ou_un_jeu_inconnu(
    client: TestClient, donnees_tournoi: dict[str, int | str], champ: str, detail: str
) -> None:
    donnees_tournoi[champ] = 999_999

    creation = client.post("/tournois", json=donnees_tournoi)

    assert creation.status_code == 404
    assert creation.json() == {"detail": detail}


def test_consultation_renvoie_404_pour_un_tournoi_inconnu(client: TestClient) -> None:
    lecture = client.get("/tournois/999999")

    assert lecture.status_code == 404
    assert lecture.json() == {"detail": "Tournoi introuvable"}
