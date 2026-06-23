control = True
opcion = 0

while opcion 
    opc = int(input("Digite su opcion...: "))
    match opc:
        case 1: 
            print ("Ingresar datos")
            alumno = input("Ingrese el nombre del alumno")
            lista.append(alumno)
        case 2: 
            print ("Consultando....")
            print (lista)
        case 3: 
            print ("Borrando....")
            lista.clear()
        case 4: print ("Modificando....")
        case 5:
            print("Ha salido del programa....")
            control - False
        
        case _:       print ("Opcion invalida....")
    
