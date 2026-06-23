from clase_empleado.empleado import empleado
from clase_cliente.cliente import cliente
from clase_directivo.directivo import directivo

while True:
    print("-----menu----")
    print("1. Empleado ")
    print("2. Cliente ")
    print("3. Directivo ")
    print("4. Salir ")

    opcion = input("Elige: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        sueldo = float(input("Sueldo: "))
        
        emp = empleado(nombre, edad, sueldo)
        emp.mostrar()

    elif opcion == "2":
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        empresa = input("Empresa: ")
        telefono = input("Telefono: ")
        
        cli = cliente(nombre, edad, empresa, telefono)
        cli.mostrar()

    elif opcion == "3":
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        sueldo = float(input("Sueldo: "))
        categoria = input("Categoría: ")
        
        direc = directivo(nombre, edad, sueldo, categoria)
        direc.mostrar()

    elif opcion == "4":
        print("El proceso ha sido finalizado")
        break

    else:
        print("Opción no valida")