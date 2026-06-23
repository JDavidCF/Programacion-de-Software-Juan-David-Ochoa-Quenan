class Pago:

    def __init__(self, valor, metodo):
        self.valor = valor
        self.metodo = metodo

    def consultarPago(self):
        print(f"Valor pagado: {self.valor}")
        print(f"Metodo de pago: {self.metodo}")