from views.menu_game import menu
from views.game_funciones import registrarCOD
from views.game_funciones import registrarMinecraft
from views.game_funciones import registrarRE4
from views.game_funciones import registrarGTAV
from views.game_funciones import registrarDetroit


def controllerGame():

    compraCOD = None
    compraMinecraft = None
    compraRE4 = None
    compraGTAV = None
    compraDetroit = None

    while True:
        opcion = menu()

        if opcion == 1:
            compraCOD = registrarCOD()

        elif opcion == 2:
            compraMinecraft = registrarMinecraft()

        elif opcion == 3:
            compraRE4 = registrarRE4()

        elif opcion == 4:
            compraGTAV = registrarGTAV()

        elif opcion == 5:
            compraDetroit = registrarDetroit()

        elif opcion == 6:
            print("----------★ Consulta de tus juegos comprados ★-----------")

            if compraCOD != None:
                compraCOD.consultarCompra()
            if compraMinecraft != None:
                compraMinecraft.consultarCompra()
            if compraRE4 != None:
                compraRE4.consultarCompra()
            if compraGTAV != None:
                compraGTAV.consultarCompra()
            if compraDetroit != None:
                compraDetroit.consultarCompra()


        elif opcion == 7:
            print("❤-Gracias por usar nuestro sitio de compras-❤")

        else:
            print("La opcion no es valida")