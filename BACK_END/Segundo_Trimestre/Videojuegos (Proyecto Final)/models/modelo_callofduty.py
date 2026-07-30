class CallOfDuty:

    def __init__(self, nombre, documento, precio):
        self.nombre = nombre
        self.documento = documento
        self.precio = precio

    def mostrar(self):
        print("Videojuego: Call of Duty BO7")
        print("Cliente:", self.nombre)
        print("Documento de identidad:", self.documento)
        print("Precio:", self.precio)