import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.validation import code_postal, email_valide, mdp_robuste, telephone_valide

client = TestClient(app)


# --- email_valide (#10) ---


def test_email_valide_normal():
    assert email_valide("nassira@hetic.net") is True


def test_email_valide_limite():
    assert email_valide("sans-arobase.fr") is False
    assert email_valide("a@b") is False
    assert email_valide("a..b@site.fr") is False


def test_email_valide_erreur():
    with pytest.raises(ValueError):
        email_valide("")
    with pytest.raises(ValueError):
        email_valide("   ")


# --- mdp_robuste (#11) ---


def test_mdp_robuste_normal():
    assert mdp_robuste("Abcdef1!") is True


def test_mdp_robuste_limite():
    assert mdp_robuste("Abcde1!") is False  # 7 caractères
    assert mdp_robuste("abcdefg1!") is False  # pas de majuscule
    assert mdp_robuste("ABCDEFG1!") is False  # pas de minuscule
    assert mdp_robuste("Abcdefgh!") is False  # pas de chiffre
    assert mdp_robuste("Abcdefg12") is False  # pas de spécial


def test_mdp_robuste_erreur():
    with pytest.raises(ValueError):
        mdp_robuste("")
    with pytest.raises(ValueError):
        mdp_robuste("   ")


# --- code_postal (#12) ---


def test_code_postal_normal():
    assert code_postal("75001") is True


def test_code_postal_limite():
    assert code_postal("7500") is False
    assert code_postal("750011") is False
    assert code_postal("ABCDE") is False
    assert code_postal("00123") is False


def test_code_postal_erreur_vide():
    with pytest.raises(ValueError):
        code_postal("")


def test_code_postal_erreur_espaces():
    with pytest.raises(ValueError):
        code_postal("   ")


# --- telephone_valide (#28) ---


def test_telephone_valide_normal():
    assert telephone_valide("0612345678") is True
    assert telephone_valide("06 12 34 56 78") is True
    assert telephone_valide("+33 6 12 34 56 78") is True


def test_telephone_valide_limite():
    assert telephone_valide("061234567") is False  # 9 chiffres
    assert telephone_valide("06123456789") is False  # 11 chiffres
    assert telephone_valide("0012345678") is False  # commence par 00
    assert telephone_valide("06abcdefgh") is False  # des lettres


def test_telephone_valide_erreur():
    with pytest.raises(ValueError):
        telephone_valide("")
    with pytest.raises(ValueError):
        telephone_valide("   ")


# --- routes ---


def test_route_email_valide_normal():
    r = client.get("/validation/email_valide/nassira@hetic.net")
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_email_valide_vide():
    r = client.get("/validation/email_valide/%20")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None


def test_route_mdp_robuste_normal():
    r = client.get("/validation/mdp_robuste", params={"mdp": "Abcdef1!"})
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_mdp_robuste_avec_slash():
    r = client.get("/validation/mdp_robuste", params={"mdp": "Abc/def1!"})
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_mdp_robuste_vide():
    r = client.get("/validation/mdp_robuste", params={"mdp": ""})
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None


def test_route_code_postal_normal():
    r = client.get("/validation/code_postal/75001")
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_code_postal_vide():
    r = client.get("/validation/code_postal/%20")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None


def test_route_telephone_valide_normal():
    r = client.get("/validation/telephone_valide/0612345678")
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_telephone_valide_international():
    r = client.get("/validation/telephone_valide/%2B33612345678")
    assert r.status_code == 200
    assert r.json()["resultat"] is True


def test_route_telephone_valide_vide():
    r = client.get("/validation/telephone_valide/%20")
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] is not None
