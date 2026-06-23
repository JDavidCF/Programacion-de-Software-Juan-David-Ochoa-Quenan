class Cliente:               #Definir clase 
    nombreCliente = ""
    Direccion = ""
    Correo = ""
    Tarjetadecredito = ""                #Objetos de la clase o atributos
    Cuenta = ""
    Saldo = 0.0
    tipo = ""

#====================== Metodos =============== # 

def listarClientes(self):
    print(self.nombreCliente)
    print(self.Direccion)



#======================================================================#

class pedido:                               #Otra clase
    OrdenId = 0
    FechaPedido = ""
    FechaDespacho = ""


Cliente = Cliente()
newPedido = pedido()        

Cliente.nombreCliente = "Pedro perez"                #Definir un cliente
print (Cliente.nombreCliente)

Cliente2 = Cliente()                                #Definir otro cliente
Cliente2.nombreCliente = "Luis"
print (Cliente2.nombreCliente)



print ("=====Ingresar datos del cliente=====")            #Menu interactivo
nombreCliente = print (input("Ingrese el nombre del cliente: "))
Direccion = print (input("Ingrese la direccion del cliente"))
Tarjetadecredito = print (int(input("Ingrese el numero de la tarjeta de credito")))
Cuenta = print (input("Ingrese el numero de su cuenta"))
Saldo = print (float(input("Ingrese el saldo de la cuenta")))
tipo = print (input("Ingrese el tipo de cliente normal/preferencial/vip"))

newCliente = Cliente ()
newCliente.nombreCliente = nom                       #Tipo de dato string ??
newCliente.direccion = dire 
newCliente.Correo = correo
newCliente.Tarjetadecredito = tarjeta
newCliente.cuenta = Cuenta
new.saldo = Saldo
new.tipo = tipoCliente

print(newCliente.listarClientes())          