from views.menu_club import menu

from views.club_funciones import registrarPersona
from views.club_funciones import registrarSocio
from views.club_funciones import registrarEntrada


def controllerClub():

    persona = None
    socio = None
    entrada = None

    while True:

        opcion = menu()

        if opcion == 1:

            persona = registrarPersona()

        elif opcion == 2:

            socio = registrarSocio()

        elif opcion == 3:

            entrada = registrarEntrada()

        elif opcion == 4:

            print("-----Datos Registrados----")

            if persona != None:
                persona.consultarPersona()

            if socio != None:
                socio.consultarSocio()

            if entrada != None:
                entrada.consultarEntrada()

        elif opcion == 5:

            print("Gracias por utilizar nuestros sistema <3..")

        else:

            print("Opcion invalida")