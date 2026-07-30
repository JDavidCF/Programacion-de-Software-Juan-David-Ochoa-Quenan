class Socio:

    def __init__(self, numSocio, fechaSocio):
        self.numSocio = numSocio
        self.fechaSocio = fechaSocio

    def consultarSocio(self):
        print(f"Numero de socio: {self.numSocio}")
        print(f"Fecha de socio: {self.fechaSocio}")