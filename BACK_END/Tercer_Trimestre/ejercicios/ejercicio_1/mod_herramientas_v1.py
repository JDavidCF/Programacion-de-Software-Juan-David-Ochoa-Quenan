from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from schema import Herramienta

app = FastAPI(
    title="API de Herramientas",
    description="Estoy intentando hacer un ejercicio"
)
    

@app.post("/crear herramienta/")
async def create_herramienta(herramienta: Herramienta):
    return {"id": herramienta.id,                                     
            "nombre": herramienta.nombre, 
            "precio_compra": herramienta.precio_compra, 
            "anios_vida_util": herramienta.anios_vida_util,
            }

    depreciacion_anual = precio_compra / anios_vida_util

    if anios_vida_util <= 0:
        return HTTPException(status_code=400, detail="ta mal")