from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_sante_renvoie_code_200():
    reponse = client.get("/sante")
    assert reponse.status_code == 200


def test_sante_renvoie_le_format_commun():
    reponse = client.get("/sante")
    assert reponse.json() == {
        "resultat": {"statut": "ok"},
        "erreur": None,
        "version": "1.1.0",
    }
