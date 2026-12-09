from fastapi import FastAPI

from app.conversion import router as conversion_router
from app.erreurs import VERSION, installer_gestionnaires, reponse
from app.lot import router as lot_router
from app.math import router as math_router
from app.texte import router as texte_router
from app.validation import router as validation_router

app = FastAPI(
    title="API de petits outils",
    version=VERSION,
)

installer_gestionnaires(app)

app.include_router(conversion_router)
app.include_router(math_router)
app.include_router(texte_router)
app.include_router(validation_router)
app.include_router(lot_router)


@app.get("/sante")
def sante() -> dict:
    """Indique que l'API est démarrée et répond."""
    return reponse({"statut": "ok"})
