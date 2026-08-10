from fastapi import FastAPI
from pydantic import BaseModel
from schema import Item

app = FastAPI(
    title="Ejercicio para aprender endpoints :b",
    description="Estoy aprendiendo a usar los endpoints en FastAPI ojala quede bien"

)

@app.get("/items/")  #ENDPOINT GET 
def read_items():
    return [{"nombre": "Item 1"}, {"nombre": "Item 2"}]

@app.post("/items/") #ENDPOINT POST
def create_item(item: Item): #parametro item de tipo Item que se definio en schema.py
    return {"id": item.id, "name": item.name, "document": item.document} #aqui se retorna un diccionario con los datos recibidos en la solicitud POST, utilizando los atributos del objeto item que se creó a partir de la clase Item.