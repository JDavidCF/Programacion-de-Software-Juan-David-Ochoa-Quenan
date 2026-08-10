from pydantic import base_model

class Vehiculo(base_model):
    id: int
    placa: int
    marca: str
    modelo_anio: int
    precio_alquiler: float 
