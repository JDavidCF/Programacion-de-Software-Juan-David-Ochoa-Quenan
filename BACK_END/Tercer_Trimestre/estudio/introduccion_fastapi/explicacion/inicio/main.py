from fastapi import FastAPI  #Desde fastapi importamos FastAPI para poder crear nuestra aplicación web
from pydantic import BaseModel #Validacion de datos y manejo de errores de enviar tipo de datos incorrectos al API

class Item(BaseModel):  #Creamos una clase Item que hereda de BaseModel para definir la estructura de los datos que recibiremos en las solicitudes
    nombre: str #tipo string
    edad: int   #tipo entero 

app = FastAPI(
     title="Mi primera API con FastAPI", 
    description="Esta es mi primera API creada con FastAPI es dificil?"
    ) #App es el nombre de la aplicacion y FastAPI() es la clase que nos permite crear la aplicación web

@app.get("/")   #Decorador que indica que la función root() se ejecutará cuando se haga una solicitud GET a la ruta raíz ("/") de la aplicación
def root():
    return {"message": "Hola FastAPI :D"}

@app.post("/items/") #Decorador que indica que la función create_item() se ejecutará cuando se haga una solicitud POST a la ruta "/users/" de la aplicación
def create_item(item: Item): #Creamos una función create_item() que recibe un parámetro item de tipo Item (la clase que definimos anteriormente) 
    return {"nombre": item.nombre, "edad": item.edad} #Retornamos un diccionario con los datos recibidos en la solicitud