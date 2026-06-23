class Entrada:

    def __init__(self, localizador, precio):
        self.localizador = localizador
        self.precio = precio

    def consultarEntrada(self):
        print(f"Localizador: {self.localizador}")
        print(f"Precio: {self.precio}")