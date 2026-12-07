import pytest
from fastapi.testclient import TestClient


def test_jeux_crees_apparaissent_dans_la_liste_avec_leurs_genres(client: TestClient) -> None:
    jeux = [
        {"nom": "Rocket League", "genre": "Sport"},
        {"nom": "Tekken 8", "genre": "Combat"},
    ]
    jeux_crees = []
    for jeu in jeux:
        creation = client.post("/jeux", json=jeu)

        assert creation.status_code == 201
        identifiant = creation.json()["id"]
        assert isinstance(identifiant, int)
        jeu_cree = {"id": identifiant, **jeu}
        assert creation.json() == jeu_cree
        jeux_crees.append(jeu_cree)

    liste = client.get("/jeux")

    assert liste.status_code == 200
    assert liste.json() == jeux_crees


@pytest.mark.parametrize("champ", ["nom", "genre"])
def test_ajout_refuse_un_nom_ou_un_genre_vide(client: TestClient, champ: str) -> None:
    jeu = {"nom": "Tekken 8", "genre": "Combat"}
    jeu[champ] = "   "

    creation = client.post("/jeux", json=jeu)

    assert creation.status_code == 422
    assert creation.json()["detail"][0]["loc"] == ["body", champ]
