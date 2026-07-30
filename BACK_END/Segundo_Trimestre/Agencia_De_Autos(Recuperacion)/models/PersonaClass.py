class Persona:

    def __init__(self, nom, dni, edad):
        self.nombre = nom
        self.dni = dni
        self.edad = edad

    def consultarPersona(self):
        print(f"Nombre: {self.nombre}")
        print(f"DNI: {self.dni}")
        print(f"Edad: {self.edad}")