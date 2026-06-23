class Mascota:

    def __init__(self, nom , cod):
        self.nombre = nom
        self.codigo = cod 
        
    def consultarMascotas(self, mascotas):
        for i  in mascotas.values():
            print(f"La mascota {i} con codigo {i} ha sido registrada...." )
    
    def borrarMascota(self):
        print(f"La mascota {self.nombre} ha sido borrada.....")
        self.nombre = ""
        self.codigo = 0
