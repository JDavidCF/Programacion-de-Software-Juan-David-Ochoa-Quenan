from pydantic import BaseModel

class Herramienta(BaseModel):
    id: int
    nombre: str
    precio_compra: float
    anios_vida_util: int
    depreciacion_anual: float