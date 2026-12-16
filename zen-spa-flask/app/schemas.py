from pydantic import BaseModel
from typing import Optional

# Response DTO
class MasajeDTO(BaseModel):
    id: int
    nombre: str
    duracion: int
    precio: float
    individual: bool
    user_id: str
    filename: Optional[str] = None

    class Config:
        from_attributes = True


# Creation DTO
class MasajeCreateDTO(BaseModel):
    nombre: str
    duracion: int
    precio: float
    individual: bool
    user_id: str
    filename: Optional[str] = None