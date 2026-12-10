import pytest
from fastapi.testclient import TestClient

from app.erreurs import VERSION
from app.main import app
from app.texte import compter_mots, compter_voyelles, est_palindrome, inverser

client = TestClient(app)


# --- Tests de la fonction inverser ---


def test_inverser_cas_normal():
    assert inverser("bonjour") == "ruojnob"


def test_inverser_cas_limite_un_seul_caractere():
    assert inverser("a") == "a"


def test_inverser_cas_erreur_texte_vide():
    with pytest.raises(ValueError):
        inverser("")


def test_inverser_cas_erreur_uniquement_des_espaces():
    with pytest.raises(ValueError):
        inverser("   ")


def test_inverser_cas_erreur_pas_une_chaine():
    with pytest.raises(TypeError):
        inverser(None)


# --- Tests de la route /texte/inverser ---


def test_route_inverser_renvoie_le_format_commun():
    reponse = client.get("/texte/inverser", params={"texte": "bonjour"})
    assert reponse.status_code == 200
    assert reponse.json() == {"resultat": "ruojnob", "erreur": None, "version": VERSION}


def test_route_inverser_texte_vide_renvoie_400():
    reponse = client.get("/texte/inverser", params={"texte": ""})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] == "Le mot ne peut pas être vide."


# --- Tests de la fonction est_palindrome ---


def test_est_palindrome_cas_normal_vrai():
    assert est_palindrome("kayak") is True


def test_est_palindrome_cas_normal_faux():
    assert est_palindrome("bonjour") is False


def test_est_palindrome_cas_limite_majuscules():
    assert est_palindrome("Kayak") is True


def test_est_palindrome_cas_limite_phrase_avec_espaces():
    assert est_palindrome("esope reste ici et se repose") is True


def test_est_palindrome_cas_limite_un_seul_caractere():
    assert est_palindrome("a") is True


def test_est_palindrome_cas_erreur_texte_vide():
    with pytest.raises(ValueError):
        est_palindrome("")


def test_est_palindrome_cas_erreur_uniquement_des_espaces():
    with pytest.raises(ValueError):
        est_palindrome("   ")


def test_est_palindrome_cas_erreur_pas_une_chaine():
    with pytest.raises(TypeError):
        est_palindrome(None)


# --- Tests de la route /texte/est_palindrome ---


def test_route_est_palindrome_renvoie_vrai():
    reponse = client.get("/texte/est_palindrome", params={"texte": "kayak"})
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] is True


def test_route_est_palindrome_renvoie_faux():
    reponse = client.get("/texte/est_palindrome", params={"texte": "bonjour"})
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] is False


def test_route_est_palindrome_texte_vide_renvoie_400():
    reponse = client.get("/texte/est_palindrome", params={"texte": ""})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None


# --- Tests de la fonction compter_voyelles ---


def test_compter_voyelles_cas_normal():
    assert compter_voyelles("bonjour") == 3


def test_compter_voyelles_cas_limite_majuscules():
    assert compter_voyelles("BONJOUR") == 3


def test_compter_voyelles_cas_limite_accents():
    assert compter_voyelles("été") == 2


def test_compter_voyelles_cas_limite_aucune_voyelle():
    assert compter_voyelles("bcdfg") == 0


def test_compter_voyelles_cas_erreur_texte_vide():
    with pytest.raises(ValueError):
        compter_voyelles("")


def test_compter_voyelles_cas_erreur_uniquement_des_espaces():
    with pytest.raises(ValueError):
        compter_voyelles("   ")


def test_compter_voyelles_cas_erreur_pas_une_chaine():
    with pytest.raises(TypeError):
        compter_voyelles(None)


# --- Tests de la route /texte/compter_voyelles ---


def test_route_compter_voyelles_renvoie_le_resultat():
    reponse = client.get("/texte/compter_voyelles", params={"texte": "bonjour"})
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] == 3


def test_route_compter_voyelles_texte_vide_renvoie_400():
    reponse = client.get("/texte/compter_voyelles", params={"texte": ""})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None


# --- Tests de la fonction compter_mots ---


def test_compter_mots_cas_normal():
    assert compter_mots("bonjour tout le monde") == 4


def test_compter_mots_cas_limite_un_seul_mot():
    assert compter_mots("bonjour") == 1


def test_compter_mots_cas_limite_espaces_multiples():
    assert compter_mots("  bonjour    tout   le monde  ") == 4


def test_compter_mots_cas_erreur_texte_vide():
    with pytest.raises(ValueError):
        compter_mots("   ")


def test_compter_mots_cas_erreur_pas_une_chaine():
    with pytest.raises(TypeError):
        compter_mots(None)


# --- Tests de la route /texte/compter_mots ---


def test_route_compter_mots_renvoie_le_resultat():
    reponse = client.get(
        "/texte/compter_mots", params={"texte": "bonjour tout le monde"}
    )
    assert reponse.status_code == 200
    assert reponse.json()["resultat"] == 4


def test_route_compter_mots_texte_vide_renvoie_400():
    reponse = client.get("/texte/compter_mots", params={"texte": ""})
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
