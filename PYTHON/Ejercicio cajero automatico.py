Saldo = 2000

print ("Cajero automatico")
print ("1. Ingresar dinero")
print ("2. Retirar dinero")
print ("3. Mostrar saldo")
print ("4. Salir")

opcion = int(input("Elija una opcion: "))

if opcion == 1:
    ingreso = int(input("Cuanto dinero deseas ingresar ?"))
    saldo = saldo + ingreso
    print ("Tu nuevo saldo es:", saldo)

elif opcion == 2:
    retiro = int(input("¿Cuanto dinero quiere retirar ?"))
    if retiro <= saldo:
        saldo = saldo - retiro
        print ("Retiro hecho. Tu saldo es:", saldo)
else:
            print ("No hay suficiente dinero")

elif opcion == 3:
    print ("Tu saldo actual es:", sañdp)

elif opcion == 4:
    print ("Gracias por usar el cajero.")

else:
    print ("Opcion invalida")
        