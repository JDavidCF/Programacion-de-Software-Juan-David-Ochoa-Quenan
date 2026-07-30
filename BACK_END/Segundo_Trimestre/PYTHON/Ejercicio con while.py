datos = {

    "usuario": "admin",
    "clave": "1234"

}

opcion = 0

while (opcion != 4):
    print("--------MENU-------")
    print("1. Ingresar")
    print("2. Ver datos")
    print("3.  Cambiar clave")
    print("4. Salir")

    opcion = int(input("Elije una opcion: "))
    
    if opcion == 1:
        user = input ("Usuario: ")
        pasword = int(input("clave"))

    elif opcion == 2:
        if datos != "":
            print ("Datos")

        else:
            print("Ingrese primero")

    elif opcion == 3:
        if datos != "":
            nueva = input ("Nueva clave:")
            datos["clave"] = nueva

    elif opcion == 4:
        print ("Finalizacion exitosa")