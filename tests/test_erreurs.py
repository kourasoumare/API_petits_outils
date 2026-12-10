from fastapi.testclient import TestClient

from app.erreurs import VERSION, reponse
from app.main import app

client = TestClient(app)


# --- Fonction reponse ---


def test_reponse_construit_le_format_commun():
    assert reponse(42) == {"resultat": 42, "erreur": None, "version": VERSION}


def test_reponse_accepte_un_resultat_nul():
    assert reponse(None) == {"resultat": None, "erreur": None, "version": VERSION}


# --- Gestion des erreurs ---


def test_erreur_400_d_une_route_au_format_commun():
    r = client.get("/texte/inverser", params={"texte": ""})
    assert r.status_code == 400
    assert r.json() == {
        "resultat": None,
        "erreur": "Le mot ne peut pas être vide.",
        "version": VERSION,
    }


def test_entree_du_mauvais_type_renvoie_400_et_non_422():
    r = client.get("/math/factorielle/abc")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "Entrée invalide."


def test_route_inconnue_renvoie_404_au_format_commun():
    r = client.get("/route/qui/n/existe/pas")
    assert r.status_code == 404
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None
    assert r.json()["version"] == VERSION
