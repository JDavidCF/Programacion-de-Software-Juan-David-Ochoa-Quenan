
def leer_Articulo():
    print ("Estoy leyendo....")
    print ("Esta es otra linea de la funcion.....")
    nada = input("Ingrese el valor......")


   # print(nada)
    return nada


#print ("codigo con return", leer_Articulo())
#leer_Articulo()
#print ("Esta linea no forma parte de la funcion.....")



def funcionConArgumentos(sum1, sum2, nombre):
    res = (sum1 + sum2, nombre)
    return res

dato = funcionConArgumentos(2.4521, 3, "Juan David")

#print ("El resultado es :" , dato)


#funcion con argumentos sin retorno
#funcion con argumentos con retorno


def noRetornoNada (n1, n2, n3):
    dato = (n1+n2+n3)
    return (dato)
calculo = noRetornoNada (1,2,3)

print(calculo)