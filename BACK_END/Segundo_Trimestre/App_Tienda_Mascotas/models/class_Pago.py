class Pago:
    def __init__(self, id, fechaPago, pago):
        self.id = id
        self.fechaPago = fechaPago
        self.pago = pago 
        
    def consultarPagos(self, pagos):
        pago = {
            "id" : "0001",
            "fechaPAgo": "01/01/2025: 10:35:32",
            "pago": "$150.000"
        }
        return pago
