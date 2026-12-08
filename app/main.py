from fastapi import FastAPI

from app.conversion import router as conversion_router
from app.lot import router as lot_router
from app.math import router as math_router
from app.texte import router as texte_router
from app.validation import router as validation_router

app = FastAPI(
    title="API de petits outils",
    version="0.1.0",
)

app.include_router(conversion_router)
app.include_router(texte_router)
app.include_router(math_router)
app.include_router(validation_router)
app.include_router(lot_router)


@app.get("/sante")
def sante() -> dict[str, str]:
    """Indique que l'API est démarrée et répond."""
    return {"statut": "ok"}
