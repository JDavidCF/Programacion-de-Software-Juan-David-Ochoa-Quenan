from models.classMascota import Mascota
from models.class_Pago import Pago
from views.funciones_Mascotas import registrarMascota
from views.menu import menu , menuMascota, menuPagos
import subprocess , time
global mascota

def controllerMascota():
    control = True
    subprocess.call("cls", shell=True)
    while (control):
        menu()
        opc = int(input("Digite la opcion..."))
        match(opc):
            case 1:
                subprocess.call("cls", shell=True)
                menuMascota()
                opcmascota = int(input("Digite la opcion..."))
                match(opcmascota):
                    case 1:
                        mascota = registrarMascota()
                    case 2:
                        print("Consultando")
                        mascota.consultarMascotas(mascota)
                    case 4:
                        print("")
                    case 5:
                        subprocess.call("cls", shell=True)
                        print("Saliendo....")
                        time.sleep(3)    
                    case _:
                        print("Esa opcion no es valida......")                     
            case 2:
                subprocess.call("cls", shell=True)
                menuPagos()
                opcPagos = int(input("Digite su opción....."))
                match(opcPagos):
                    case 1:                         
                        print("Consultar pagos del mes....")
                        pagos = Pago("","","")
                        listadoPagos = pagos.consultarPagos("")
                        # print(listadoPagos)
                        subprocess.call("cls", shell=True)
                        print(f"El pago con id {listadoPagos["id"]}"
                            f" de fecha {listadoPagos["fechaPAgo"]}"
                            f" por valor de {listadoPagos["pago"]}")
                        time.sleep(2)
                    case 2:
                        subprocess.call("cls", shell=True)
                        print("Saliendo....")
                        time.sleep(2)
                    case _:
                        print("Ese valor no es valido......")
                time.sleep(1)

            case 3:
                print("")
            case 4:
                control = False
                subprocess.call("cls", shell=True)
                print("Saliendo....")
                time.sleep(3)
            case _:
                print("Esa opcion no es valida......")                     

