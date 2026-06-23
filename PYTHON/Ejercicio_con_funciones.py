#def elevar (a, b):
    #return a**b 

#resultado = elevar (2, 3)
#print(resultado)


#def elevar (p , q):
    #dato = (p ** q )
    #print( dato)

#num1 = float (input("Ingrese el primer valor...."))
#num2 = float (input("Ingrese el segundo valor..."))
#elevar( num1, num2 )

#def mostrarNombre( dato):
    #print ("El nombre digitado es : ", dato)

    #nombre = input("Escriba su nombre")
    #mostrarNombre(nombre)

def guardarEmpleado ( empleado):
    print ("El empleado: " , empleado["id"] , "con nombre: " , empleado["nombre"],
           "Ha sido guardado....."
    )

    print (empleado)
    



Empleado = {}

id = input ("Digite el id del empleado.....")
nombre = input ("Digite el nombre del empleado:")
cargo = input ("Escriba el cargo del empleado:")

Empleado["id"] = id
Empleado["Nombre"] = nombre
Empleado["Cargo"] = cargo

guardarEmpleado(Empleado)