from clase_empleado.empleado import empleado

class directivo(empleado):


    def _init_ (self, nombre, edad, sueldo_bruto, categoria):
        super (). _init_ (nombre, edad , sueldo_bruto)
        self.categoria = categoria


    def mostrar (self):
        super (). mostrar()
        print (f"categoria:  {self.categoria}")
