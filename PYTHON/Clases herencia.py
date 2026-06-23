class persona:


    def _init_ (self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}" )

class empleado(persona):


    def _init_ (self, nombre, edad, sueldo_bruto):
        super (). _init_ (nombre, edad) 
        self.sueldo_bruto = sueldo_bruto
 

    def calcular_salario_neto(self):
        return self.sueldo_bruto


    def mostrar (self):
        super(). mostrar ()
        print(f"Sueldo bruto:  {self.sueldo_bruto}")
        print(f"Sueldo neto: {self.calcular_salario_neto}")


class cliente(persona):


    def _init_ (self, nombre, edad, nombre_empresa, telefono):
        super (). _init_ (nombre, edad)
        self.nombre_empresa = nombre_empresa
        self.telefono = telefono


    def mostrar (self):
        super(). mostrar ()
        print (f"Empresa:  {self.nombre_empresa}")
        print (f"Telefono: {self.telefono}")

    

class directivo(empleado):


    def _init_ (self, nombre, edad, sueldo_bruto, categoria):
        super (). _init_ (nombre, edad , sueldo_bruto)
        self.categoria = categoria


    def mostrar (self):
        super (). mostrar()
        print (f"categoria:  {self.categoria}")


