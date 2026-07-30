from models.CallOfDutyClass import CallOfDuty
from models.MinecraftClass import Minecraft
from models.ResidentEvil4Class import ResidentEvil4
from models.GTAVClass import GTAV
from models.DetroitClass import Detroit


def registrarCOD():

    nombre = input(" ⚗︎ Nombre del cliente: ")
    documento = input(" ✉ Documento: ")
    valor = input(" $ Valor pagado: ")
    return CallOfDuty(nombre, documento, valor)

def registrarMinecraft():

    nombre = input(" ⚗︎ Nombre del cliente: ")
    documento = input(" ✉ Documento: ")
    valor = input(" $ Valor pagado: ")
    return Minecraft(nombre, documento, valor)

def registrarRE4():

    nombre = input(" ⚗︎ Nombre del cliente: ")
    documento = input(" ✉ Documento: ")
    valor = input(" $ Valor pagado: ")
    return ResidentEvil4(nombre, documento, valor)

def registrarGTAV():

    nombre = input(" ⚗︎ Nombre del cliente: ")
    documento = input(" ✉ Documento: ")
    valor = input(" $ Valor pagado: ")
    return GTAV(nombre, documento, valor)

def registrarDetroit():

    nombre = input(" ⚗︎ Nombre del cliente: ")
    documento = input(" ✉ Documento: ")
    valor = input(" $ Valor pagado: ")
    return Detroit(nombre, documento, valor)