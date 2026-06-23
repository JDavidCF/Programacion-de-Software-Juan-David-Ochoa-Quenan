class Carnet:

    def __init__(self, fechaCarnet, numCarnet, cuota):
        self.fechaCarnet = fechaCarnet
        self.numCarnet = numCarnet
        self.cuota = cuota

    def consultarCarnet(self):
        print(f"Fecha carnet: {self.fechaCarnet}")
        print(f"Numero carnet: {self.numCarnet}")
        print(f"Cuota: {self.cuota}")