from fastapi import FastAPI
from schema import Modulo
from database import obtener_conexion, inicializar_db

app = FastAPI()

inicializar_db()

@app.get("/")
def inicio():
    return {"mensaje": "API funcionando"}

@app.get("/modulos")
def obtener_modulos():
    with obtener_conexion() as conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM modulos")
        filas = cursor.fetchall()
        return [dict(fila) for fila in filas]

@app.post("/modulos")
def crear_modulo(modulo: Modulo):
    with obtener_conexion() as conexion:
        cursor = conexion.cursor()

        query = """
        INSERT INTO modulos (id, titulo, lenguaje, horas, disponible)
        VALUES (?, ?, ?, ?, ?)
        """

        cursor.execute(query, (
            modulo.id,
            modulo.titulo,
            modulo.lenguaje,
            modulo.horas,
            modulo.disponible
        ))

        conexion.commit()

        return {
            "mensaje": "Módulo guardado",
            "modulo": modulo
        }