class Abonado:

    def __init__(self, numAbono, fechaAbono):
        self.numAbono = numAbono
        self.fechaAbono = fechaAbono

    def consultarAbonado(self):
        print(f"Numero de abono: {self.numAbono}")
        print(f"Fecha de abono: {self.fechaAbono}")