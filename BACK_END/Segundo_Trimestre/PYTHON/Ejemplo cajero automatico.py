saldo = 2000


print ("Cajero automatico")
print ("1. Ingresar dinero")
print ("2. Retirar dinero")
print ("3. Mostrar saldo")
print ("4. Salir")

opc = int(input ("Digite la opcion: "))
match opc:
     case 1:
        ingreso = float (input("Ingrese el valor a guardar: "))
        saldo >= ingreso
        print ("Nuevo saldo: ")
     case 2:
        retiro = float (input("Ingrese el valor a retirar: "))
        saldo <= retiro
        print ("Su nuevo saldo es: ", saldo)
     case 3:
        print ("Su saldo es: ", saldo)
     case 4:
        print ("Finalizacion exitosa")