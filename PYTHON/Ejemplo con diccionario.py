# Diccionarios:

pedido = {
    "codigo" : 1234,
    "cliente" : "sena",
    "producto" : "portatil",
    "precio" : 12345
}

# print ( pedido["codigo"] , pedido["cliente"])    ---- Para imprimir  varias variables
# print ( pedido["precio"])
# print ( pedido["producto"])    ----- imprimir varias variables de otra manera


# El for in sirve para recorrer cada valor del diccionario y cada valor se guarda temporalmente en a
# valvues para definir que mostrar si los valores o la key

# for a in pedido.values():  ------ imprimir  un valor en especifico
  #  print (a)

for key , val in pedido.items():                                 # imprimir varias cosas como la key o los valvues
    print("Esta es la llave: ", key , "Y este es el valor: " , val)