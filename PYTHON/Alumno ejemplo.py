alumno = []
dato = input ("Agregue el nombre: ")
alumno.append (dato)
dato2 = input ("Agregue el apellido: ")
alumno.append(dato2)

for a in alumno:
    a.remove ("x")

print(alumno)