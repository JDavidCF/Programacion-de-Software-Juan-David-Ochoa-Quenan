class Agencia:

    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def consultarAgencia(self):
        print(f"Agencia: {self.nombre}")
        print(f"Telefono: {self.telefono}")