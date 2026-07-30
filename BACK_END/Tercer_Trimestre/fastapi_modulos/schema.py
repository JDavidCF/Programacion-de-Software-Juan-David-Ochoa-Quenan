from pydantic import BaseModel

class Modulo(BaseModel):
    id: int
    titulo: str
    lenguaje: str
    horas: int
    disponible: bool = True