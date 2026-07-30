from views.menu_videojuegos import menu

from models.modelo_gtav import GTAV
from models.modelo_minecraft import Minecraft
from models.modelo_callofduty import CallOfDuty
from models.modelo_detroit import Detroit
from models.modelo_subnautica import Subnautica


def guardar(nombre, documento, precio):
    archivo = open("data/videojuegos.txt", "a")
    archivo.write(nombre + " " + documento + " " + precio + "\n")
    archivo.close()
    print("Se ha guardado")


def leer():
    try:
        archivo = open("data/videojuegos.txt", "r")
        print("Los datos han sido guardados :)")
        print(archivo.read())
        archivo.close()
    except:
        print("No hay datos")


def controladorVideojuegos():

    v1 = None
    v2 = None
    v3 = None
    v4 = None
    v5 = None

    while True:
        op = menu()

        if op == 1:
            nombre = input("Nombre: ")
            documento = input("Documento de identidad: ")
            precio = input("Precio del videojuego: ")

            v1 = GTAV(nombre, documento, precio)
            guardar(nombre, documento, precio)

        elif op == 2:
            nombre = input("Nombre: ")
            documento = input("Documento de identidad: ")
            precio = input("Precio del videojuego: ")

            v2 = Minecraft(nombre, documento, precio)
            guardar(nombre, documento, precio)

        elif op == 3:
            nombre = input("Nombre: ")
            documento = input("Documento de identidad: ")
            precio = input("Precio del videojuego: ")

            v3 = CallOfDuty(nombre, documento, precio)
            guardar(nombre, documento, precio)

        elif op == 4:
            nombre = input("Nombre: ")
            documento = input("Documento de identidad: ")
            precio = input("Precio del videojuego: ")

            v4 = Detroit(nombre, documento, precio)
            guardar(nombre, documento, precio)

        elif op == 5:
            nombre = input("Nombre: ")
            documento = input("Documento de identidad: ")
            precio = input("Precio del videojuego: ")

            v5 = Subnautica(nombre, documento, precio)
            guardar(nombre, documento, precio)

        elif op == 6:
            print("Los registros son :")
            if v1 != None: v1.mostrar()
            if v2 != None: v2.mostrar()
            if v3 != None: v3.mostrar()
            if v4 != None: v4.mostrar()
            if v5 != None: v5.mostrar()

        elif op == 7:
            leer()

        elif op == 8:
            print("Gracias por usar nuestro sistema ♥")
            break

        else:
            print("la opcion es incorrecta :(")