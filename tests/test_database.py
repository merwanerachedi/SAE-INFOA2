import pytest
from sqlalchemy import Engine, text
from sqlalchemy.orm import Session


@pytest.mark.parametrize("valeur", [1, 2])
def test_transaction_isolee_meme_apres_commit(
    session: Session, moteur_test: Engine, valeur: int
) -> None:
    assert session.scalar(text("SELECT current_database()")) == moteur_test.url.database
    assert session.scalar(text("SELECT to_regclass('public.sonde_transaction')")) is None
    session.execute(text("CREATE TABLE sonde_transaction (valeur integer NOT NULL)"))
    session.execute(text("INSERT INTO sonde_transaction VALUES (:valeur)"), {"valeur": valeur})
    session.commit()
    assert session.scalar(text("SELECT valeur FROM sonde_transaction")) == valeur
    with moteur_test.connect() as connexion:
        assert connexion.scalar(text("SELECT to_regclass('public.sonde_transaction')")) is None
