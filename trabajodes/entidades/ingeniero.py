from entidades.empleado import Empleado

class Ingeniero(Empleado):
    def __init__(self, nombre, id_empleado, sueldo_base, vale_gasolina):
        super().__init__(nombre, id_empleado, sueldo_base)
        self.vale_gasolina = vale_gasolina

    def calcular_sueldo(self):
        return self.sueldo_base + self.vale_gasolina

    def mostrar_datos(self):
        datos_base = super().mostrar_datos()
        return f"Ingeniero {datos_base}, Vale Gasolina: ${self.vale_gasolina:.2f}, Sueldo Final: ${self.calcular_sueldo()}"