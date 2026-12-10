from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.conversion import celsius_fahrenheit
from app.erreurs import reponse
from app.math import factorielle
from app.texte import inverser
from app.validation import email_valide

router = APIRouter(tags=["lot"])


class RequeteLot(BaseModel):
    operation: str
    valeurs: list[int | float | str]


OPERATIONS = {
    "factorielle": factorielle,
    "inverser": inverser,
    "celsius_fahrenheit": celsius_fahrenheit,
    "email_valide": email_valide,
}


def traiter_lot(operation: str, valeurs: list) -> list[dict]:
    fonction = OPERATIONS[operation]
    reponses = []
    for valeur in valeurs:
        try:
            resultat = fonction(valeur)
            reponses.append({"valeur": valeur, "resultat": resultat, "erreur": None})
        except (ValueError, TypeError, AttributeError) as erreur:
            reponses.append({"valeur": valeur, "resultat": None, "erreur": str(erreur)})
    return reponses


@router.post("/lot")
def route_lot(requete: RequeteLot) -> dict:
    if requete.operation not in OPERATIONS:
        raise HTTPException(
            status_code=400, detail=f"Opération inconnue : {requete.operation}"
        )
    reponses = traiter_lot(requete.operation, requete.valeurs)
    return reponse(reponses)
