class CallOfDuty:


    def __init__(self, nombreCliente, documento, valorPago):


        self.nombreCliente = nombreCliente
        self.documento = documento
        self.valorPago = valorPago
        self.videojuego = "Call Of Duty Black Ops 7"


    def consultarCompra(self):
        


        print("\n   ➡︎   Compra de Call Of Duty Black Ops 7")

        print("Cliente:", self.nombreCliente)
        print("Documento:", self.documento)
        print("Juego:", self.videojuego)
        print("Valor Pagado:", self.valorPago)