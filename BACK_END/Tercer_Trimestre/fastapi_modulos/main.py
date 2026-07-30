from fastapi import FastAPI
from schema import Modulo
import json
import os

app = FastAPI()

ARCHIVO = "modulos.json"

def cargar_modulos():
    if not os.path.exists(ARCHIVO):
        return []

    with open(ARCHIVO, "r", encoding="utf-8") as archivo:
        try:
            return json.load(archivo)
        except:
            return []

def guardar_modulos(modulos):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(modulos, archivo, indent=4)


@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}


@app.get("/modulos")
def obtener_modulos():
    return cargar_modulos()

@app.post("/modulos")
def crear_modulo(modulo: Modulo):
    modulos = cargar_modulos()

    nuevo = modulo.model_dump()
    modulos.append(nuevo)
    guardar_modulos(modulos)

    return {
        "mensaje": "Módulo guardado",   
        "modulo": nuevo
    }