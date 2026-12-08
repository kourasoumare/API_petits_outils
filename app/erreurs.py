"""Format de réponse commun à toute l'API et gestion centralisée des erreurs."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

VERSION = "1.1.0"


def reponse(resultat):
    """Construit une réponse de succès au format commun."""
    return {"resultat": resultat, "erreur": None, "version": VERSION}


def reponse_erreur(message: str, code: int) -> JSONResponse:
    """Construit une réponse d'erreur au format commun, avec le bon code HTTP."""
    return JSONResponse(
        status_code=code,
        content={"resultat": None, "erreur": message, "version": VERSION},
    )


async def gerer_http_exception(
    request: Request, exc: StarletteHTTPException
) -> JSONResponse:
    """Remet au format commun les erreurs HTTP (400 des routes, 404 route inconnue...)."""
    return reponse_erreur(str(exc.detail), exc.status_code)


async def gerer_erreur_validation(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Transforme les erreurs de validation de FastAPI (422) en erreurs 400."""
    return reponse_erreur("Entrée invalide.", 400)


def installer_gestionnaires(app: FastAPI) -> None:
    """Branche les gestionnaires d'erreurs sur l'application."""
    app.add_exception_handler(StarletteHTTPException, gerer_http_exception)
    app.add_exception_handler(RequestValidationError, gerer_erreur_validation)
