"""Module validation : email_valide, mdp_robuste, code_postal, telephone_valide."""

import re

from fastapi import APIRouter, HTTPException

from app.erreurs import reponse

router = APIRouter(prefix="/validation", tags=["validation"])

EMAIL_VIDE = "L'email ne peut pas être vide."
MDP_VIDE = "Le mot de passe ne peut pas être vide."
CODE_POSTAL_VIDE = "Le code postal ne peut pas être vide."
TELEPHONE_VIDE = "Le numéro de téléphone ne peut pas être vide."

_EMAIL_RE = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$"
)
_CODE_POSTAL_RE = re.compile(r"^\d{5}$")
_TELEPHONE_RE = re.compile(r"^(?:0|\+33|0033)[1-9]\d{8}$")


def email_valide(email: str) -> bool:
    """Vrai si l'email a un format valide (ex : nom@domaine.fr)."""
    if not email or not email.strip():
        raise ValueError(EMAIL_VIDE)
    email = email.strip()
    if ".." in email:
        return False
    return bool(_EMAIL_RE.match(email))


def mdp_robuste(mdp: str) -> bool:
    """Vrai si le mot de passe a au moins 8 caractères, une majuscule,
    une minuscule, un chiffre et un caractère spécial."""
    if not mdp or not mdp.strip():
        raise ValueError(MDP_VIDE)
    return (
        len(mdp) >= 8
        and any(c.isupper() for c in mdp)
        and any(c.islower() for c in mdp)
        and any(c.isdigit() for c in mdp)
        and any(not c.isalnum() for c in mdp)
    )


def code_postal(code: str) -> bool:
    """Vrai si le code postal français est valide : 5 chiffres, sans commencer par 00."""
    if not code or not code.strip():
        raise ValueError(CODE_POSTAL_VIDE)
    code = code.strip()
    if not _CODE_POSTAL_RE.match(code):
        return False
    return not code.startswith("00")


def telephone_valide(numero: str) -> bool:
    """Vrai si le numéro est un téléphone français valide.

    Formats acceptés : 0612345678, 06 12 34 56 78, +33 6 12 34 56 78.
    """
    if not numero or not numero.strip():
        raise ValueError(TELEPHONE_VIDE)
    numero = re.sub(r"[ .\-]", "", numero.strip())
    return bool(_TELEPHONE_RE.match(numero))


@router.get("/email_valide/{valeur}")
def route_email_valide(valeur: str) -> dict:
    try:
        return reponse(email_valide(valeur))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/mdp_robuste")
def route_mdp_robuste(mdp: str) -> dict:
    try:
        return reponse(mdp_robuste(mdp))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/code_postal/{valeur}")
def route_code_postal(valeur: str) -> dict:
    try:
        return reponse(code_postal(valeur))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur


@router.get("/telephone_valide/{valeur}")
def route_telephone_valide(valeur: str) -> dict:
    try:
        return reponse(telephone_valide(valeur))
    except ValueError as erreur:
        raise HTTPException(status_code=400, detail=str(erreur)) from erreur
