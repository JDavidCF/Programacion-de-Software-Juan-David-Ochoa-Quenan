from clase_persona.persona import persona

class empleado(persona):


    def _init_ (self, nombre, edad, sueldo_bruto):
        super (). _init_ (nombre, edad) 
        self.sueldo_bruto = sueldo_bruto
 

    def calcular_salario_neto(self):
        return self.sueldo_bruto * 0.5


    def mostrar (self):
        super(). mostrar ()
        print(f"Sueldo bruto:  {self.sueldo_bruto}")
        print(f"Sueldo neto: {self.calcular_salario_neto}")