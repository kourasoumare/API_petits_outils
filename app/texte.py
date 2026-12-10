from fastapi import APIRouter, HTTPException

from app.erreurs import reponse

router = APIRouter(prefix="/texte", tags=["texte"])

VOYELLES = "aeiouyàâäéèêëîïôöùûüÿ"


# --- Fonctions ---


def inverser(mot: str) -> str:
    """Renvoie le texte lu de droite à gauche. Lève une erreur si le texte est invalide."""
    if not isinstance(mot, str):
        raise TypeError("Le mot doit être une chaîne de caractères.")
    elif mot == "":
        raise ValueError("Le mot ne peut pas être vide.")
    elif mot.strip() == "":
        raise ValueError("Le mot ne peut pas être composé uniquement d'espaces.")
    else:
        return mot[::-1]


def est_palindrome(mot: str) -> bool:
    """Indique si le texte se lit pareil dans les deux sens, sans tenir compte des majuscules ni des espaces."""
    if not isinstance(mot, str):
        raise TypeError("Le mot doit être une chaîne de caractères.")
    texte_nettoye = mot.lower().replace(" ", "")
    return texte_nettoye == inverser(texte_nettoye)


def compter_voyelles(mot: str) -> int:
    """Renvoie le nombre de voyelles du texte, accentuées comprises, sans tenir compte des majuscules."""
    if not isinstance(mot, str):
        raise TypeError("Le mot doit être une chaîne de caractères.")
    elif mot.strip() == "":
        raise ValueError("Le mot ne peut pas être vide.")
    return sum(1 for lettre in mot.lower() if lettre in VOYELLES)


def compter_mots(texte: str) -> int:
    """Renvoie le nombre de mots du texte (séparés par des espaces)."""
    if not isinstance(texte, str):
        raise TypeError("Le texte doit être une chaîne de caractères.")
    elif texte.strip() == "":
        raise ValueError("Le texte ne peut pas être vide.")
    return len(texte.split())


# --- Routes ---


@router.get("/inverser")
def route_inverser(texte: str) -> dict:
    """Inverse le texte reçu dans l'adresse (?texte=...)."""
    try:
        return reponse(inverser(texte))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/est_palindrome")
def route_est_palindrome(texte: str) -> dict:
    """Indique si le texte reçu dans l'adresse (?texte=...) est un palindrome."""
    try:
        return reponse(est_palindrome(texte))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/compter_voyelles")
def route_compter_voyelles(texte: str) -> dict:
    """Compte les voyelles du texte reçu dans l'adresse (?texte=...)."""
    try:
        return reponse(compter_voyelles(texte))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/compter_mots")
def route_compter_mots(texte: str) -> dict:
    """Compte les mots du texte reçu dans l'adresse (?texte=...)."""
    try:
        return reponse(compter_mots(texte))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
