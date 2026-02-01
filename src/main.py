from fastapi import FastAPI
from src.models import Rectangle, RectangleResult
from geometry.rectangle import perimeter, area

app = FastAPI(
    title="Geometry API",
    description="API pour calculer le périmètre et la surface d'un rectangle",
    version="0.1.0"
)

@app.post("/rectangle", response_model=RectangleResult)
def compute_rectangle(rectangle: Rectangle) -> RectangleResult:
    """
    Calcule le périmètre et la surface d'un rectangle.
    
    Args:
        rectangle: Objet contenant la largeur et la hauteur
    
    Returns:
        RectangleResult: Les dimensions et les résultats calculés
    """
    _perimeter = perimeter(rectangle.width, rectangle.height)
    _surface = area(rectangle.width, rectangle.height)
    
    return RectangleResult(
        width=rectangle.width,
        height=rectangle.height,
        perimeter=_perimeter,
        surface=_surface
    )

@app.get("/health")
def health_check():
    """Endpoint de vérification de santé"""
    return {"status": "ok"}
