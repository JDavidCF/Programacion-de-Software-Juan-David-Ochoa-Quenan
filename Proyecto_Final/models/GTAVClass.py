
class GTAV:


    def __init__(self, nombreCliente, documento, valorPago):

        self.nombreCliente = nombreCliente
        self.documento = documento
        self.valorPago = valorPago
        self.videojuego = "GTA V"


    def consultarCompra(self):

        print("\n   ➡︎   Compra de GTA V")

        print("Cliente:", self.nombreCliente)
        print("Documento:", self.documento)
        print("Juego:", self.videojuego)
        print("Valor Pagado:", self.valorPago)