class Cliente:

    def __init__(self, nom, ced, tel):
        self.nombre = nom
        self.cedula = ced
        self.telefono = tel

    def consultarCliente(self):
        print(f"Cliente: {self.nombre}")
        print(f"Cedula: {self.cedula}")
        print(f"Telefono: {self.telefono}")