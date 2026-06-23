from models.PersonaClass import Persona
from models.SocioClass import Socio
from models.EntradaClass import Entrada


def registrarPersona():

    nombre = input("Ingrese el nombre: ")
    documento = input("Ingrese el documento de identidad: ")
    edad = input("Ingrese la edad: ")

    persona = Persona(nombre, documento, edad)

    print("\nla persona a sido registrada :) ")

    return persona


def registrarSocio():

    numero = input("Ingrese el numero de socio: ")
    fecha = input("Ingrese la fecha de socio: ")

    socio = Socio(numero, fecha)

    print("\nEl socio ha sido registrado")

    return socio


def registrarEntrada():

    localizador = input("Ingrese el localizador: ")
    precio = input("Ingrese el precio: ")

    entrada = Entrada(localizador, precio)

    print("\nEntrada registrada :)")

    return entrada