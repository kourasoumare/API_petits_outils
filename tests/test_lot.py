from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_lot_valide_renvoie_un_resultat_par_valeur():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] == [
        {"valeur": 3, "resultat": 6, "erreur": None},
        {"valeur": 5, "resultat": 120, "erreur": None},
    ]


def test_lot_avec_une_valeur_invalide_ne_fait_pas_echouer_le_lot():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, -1]})
    assert reponse.status_code == 200
    resultats = reponse.json()["resultat"]
    assert resultats[0]["resultat"] == 6
    assert resultats[1]["resultat"] is None
    assert resultats[1]["erreur"] is not None


def test_lot_avec_une_operation_inconnue_renvoie_400():
    reponse = client.post("/lot", json={"operation": "truc", "valeurs": [1, 2]})
    assert reponse.status_code == 400
    assert "truc" in reponse.json()["erreur"]


def test_lot_valeur_du_mauvais_type_ne_fait_pas_echouer_le_lot():
    reponse = client.post(
        "/lot",
        json={"operation": "email_valide", "valeurs": ["nassira@hetic.net", 5]},
    )
    assert reponse.status_code == 200
    resultats = reponse.json()["resultat"]
    assert resultats[0]["resultat"] is True
    assert resultats[1]["resultat"] is None
    assert resultats[1]["erreur"] is not None
