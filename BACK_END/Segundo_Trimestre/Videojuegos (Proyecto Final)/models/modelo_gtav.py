class GTAV:

    def __init__(self, nombre, documento, precio):
        self.nombre = nombre
        self.documento = documento
        self.precio = precio

    def mostrar(self):
        print("Videojuego: GTA V")
        print("Cliente:", self.nombre)
        print("Documento de identidad:", self.documento)
        print("Precio:", self.precio)