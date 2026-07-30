from clase_persona.persona import persona

class cliente(persona):


    def _init_ (self, nombre, edad, nombre_empresa, telefono):
        super (). _init_ (nombre, edad)
        self.nombre_empresa = nombre_empresa
        self.telefono = telefono


    def mostrar (self):
        super(). mostrar ()
        print (f"Empresa:  {self.nombre_empresa}")
        print (f"Telefono: {self.telefono}")
