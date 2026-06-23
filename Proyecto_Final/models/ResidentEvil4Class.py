class ResidentEvil4:



    def __init__(self, nombreCliente, documento, valorPago):

        self.nombreCliente = nombreCliente
        self.documento = documento
        self.valorPago = valorPago
        self.videojuego = "Resident Evil 4"

        

    def consultarCompra(self):

        print("\n   ➡︎   Compra de Resident Evil 4")

        print("Cliente:", self.nombreCliente)
        print("Documento:", self.documento)
        print("Juego:", self.videojuego)
        print("Valor Pagado:", self.valorPago)