import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
URL = "/conversion/celsius_fahrenheit"


def test_celsius_normal():
    r = client.get(URL, params={"celsius": 100})
    assert r.status_code == 200
    assert r.json()["resultat"] == 212


def test_celsius_limite():
    r = client.get(URL, params={"celsius": -273.15})
    assert r.status_code == 200
    assert r.json()["resultat"] == pytest.approx(-459.67)


def test_celsius_erreur():
    r = client.get(URL, params={"celsius": -300})
    assert r.status_code == 400


def test_km_miles_normal():
    r = client.get("/conversion/km_miles", params={"km": 10})
    assert r.status_code == 200
    assert r.json()["resultat"] == pytest.approx(6.21371)


def test_km_miles_limite():
    r = client.get("/conversion/km_miles", params={"km": 0})
    assert r.status_code == 200
    assert r.json()["resultat"] == 0


def test_km_miles_erreur():
    r = client.get("/conversion/km_miles", params={"km": -5})
    assert r.status_code == 400


def test_euros_devise_normal():
    r = client.get("/conversion/euros_devise", params={"montant": 100, "devise": "USD"})
    assert r.status_code == 200
    assert r.json()["resultat"] == 108.0


def test_euros_devise_limite():
    r = client.get("/conversion/euros_devise", params={"montant": 0, "devise": "usd"})
    assert r.status_code == 200
    assert r.json()["resultat"] == 0


def test_euros_devise_erreur():
    r = client.get("/conversion/euros_devise", params={"montant": 100, "devise": "XYZ"})
    assert r.status_code == 400


def test_euros_devise_montant_negatif():
    r = client.get("/conversion/euros_devise", params={"montant": -10, "devise": "USD"})
    assert r.status_code == 400


def test_format_commun_succes():
    r = client.get("/conversion/km_miles", params={"km": 10})
    corps = r.json()
    assert corps["erreur"] is None
    assert "version" in corps


def test_format_commun_erreur():
    r = client.get("/conversion/km_miles", params={"km": -5})
    corps = r.json()
    assert r.status_code == 400
    assert corps["resultat"] is None
    assert corps["erreur"] == "La distance ne peut pas être négative."


def test_kg_livres_normal():
    r = client.get("/conversion/kg_livres", params={"kg": 10})
    assert r.status_code == 200
    assert r.json()["resultat"] == pytest.approx(22.0462)


def test_kg_livres_limite():
    r = client.get("/conversion/kg_livres", params={"kg": 0})
    assert r.status_code == 200
    assert r.json()["resultat"] == 0


def test_kg_livres_erreur():
    r = client.get("/conversion/kg_livres", params={"kg": -1})
    assert r.status_code == 400
    assert r.json()["resultat"] is None
    assert r.json()["erreur"] == "La masse ne peut pas être négative."
