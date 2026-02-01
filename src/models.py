from pydantic import BaseModel, Field

class Rectangle(BaseModel):
    width: float = Field(..., gt=0, description="Largeur du rectangle")
    height: float = Field(..., gt=0, description="Hauteur du rectangle")

class RectangleResult(BaseModel):
    width: float
    height: float
    perimeter: float
    surface: float
