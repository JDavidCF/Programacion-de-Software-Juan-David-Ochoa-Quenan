from pydantic import BaseModel

class AsignaturaCrear(BaseModel):
    nombre: str
    creditos: int
    horas_presenciales: int

class AsignaturaRespuesta(BaseModel):
    id: int
    nombre: str
    creditos: int
    horas_presenciales: int
    horas_autonomas: int
    nivel_dificultad: str

    class Config:
        from_attributes = True