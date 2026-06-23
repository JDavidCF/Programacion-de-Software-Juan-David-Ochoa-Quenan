from models.ClientClass import Cliente
from models.ReservationClass import Reservacion
from models.ClassPago import Pago


def registrarCliente():

    print("=========== REGISTRAR CLIENTE ============")

    nombre = input("Escriba su nombre: ")
    cedula = input("Digite su numero de cedula: ")
    telefono = input("Digite su numero de telefono: ")

    cliente = Cliente(nombre, cedula, telefono)

    return cliente


def registrarReservacion():

    print("============ REGISTRAR RESERVACION ===========")

    marca = input("Escriba la marca del auto: ")
    modelo = input("Escriba el modelo: ")
    color = input("Escriba el color del auto: ")

    reservacion = Reservacion(marca, modelo, color)

    return reservacion


def registrarPago():

    print("========= REGISTRAR PAGO =========")

    valor = input("Digite el valor a pagar: ")
    metodo = input("Elija su metodo de pago: ")

    pago = Pago(valor, metodo)

    return pago