#file = open("Manejo de Archivos/data1.txt", "r")                                                   
#print(file.read())
#file.close()

#-----------------------------------------------------------------------------------------#

with open ("Manejo de Archivos/data2.txt", "r") as archivo:
    lineas = archivo.readlines()
    #print (lineas)

#print (lineas)

for l in lineas:
    #print (l)      #Con salto de linea

    print (l.replace("\n", ""))
