from views.menu_agencia import menu
from views.autos_funciones import registrarCliente
from views.autos_funciones import registrarReservacion
from views.autos_funciones import registrarPago



import subprocess
import time



cliente = None
reservacion = None
pago = None


def controllerAutos():

    control = True

    while(control):

        menu()

        opc = int(input("Elija una opcionm: "))

        match(opc):

            case 1:

                subprocess.call("cls", shell=True)
                cliente = registrarCliente()
                print("El cliente ha sido registrado")
                

            case 2:

                subprocess.call("cls", shell=True)
                reservacion = registrarReservacion()
                print("La reservacion ha sido reservada correctamente")
                

            case 3:

                subprocess.call("cls", shell=True)
                pago = registrarPago()
                print("Pago realizadoo")
                
            case 4:

                subprocess.call("cls", shell=True)

                if cliente != None:
                    cliente.consultarCliente()

                if reservacion != None:
                    reservacion.consultarReservacion()

                if pago != None:
                    pago.consultarPago()

                input("Presione Enter para continuar")

            case 5:

                control = False
                print("Proceso finalizado.")

           