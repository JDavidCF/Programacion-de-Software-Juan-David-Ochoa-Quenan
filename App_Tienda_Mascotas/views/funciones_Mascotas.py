from models.classMascota import Mascota
def registrarMascota():
        mascotas = {
        "nombre" : "",
        "codigo" : 0
        }
        print("=============== Registrar Mascota ===============")
        nombre = input("Digite el nombre de la mascota: ")
        cod = int(input("Digite el codigo a registrar. "))
        print("=================================================")
        mascotas["nombre"] = nombre
        mascotas["codigo"] = cod
        mascota = Mascota( mascotas["nombre"], mascotas["codigo"])
     
        return mascota