class Palco:

    def __init__(self, idPalco, zona):
        self.idPalco = idPalco
        self.zona = zona

    def consultarPalco(self):
        print(f"ID Palco: {self.idPalco}")
        print(f"Zona: {self.zona}")