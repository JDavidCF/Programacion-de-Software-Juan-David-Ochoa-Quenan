class Tribuna:

    def __init__(self, numAsiento, grada):
        self.numAsiento = numAsiento
        self.grada = grada

    def consultarTribuna(self):
        print(f"Numero de asiento: {self.numAsiento}")
        print(f"Grada: {self.grada}")