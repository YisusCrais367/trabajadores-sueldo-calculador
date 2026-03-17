from entidades.empleado import Empleado

class Operador(Empleado):
    def __init__(self, nombre, id_empleado, sueldo_base, bono_turno):
        super().__init__(nombre, id_empleado, sueldo_base)
        self.bono_turno = bono_turno

    def calcular_sueldo(self):
        return self.sueldo_base + self.bono_turno

    def mostrar_datos(self):
        datos_base = super().mostrar_datos()
        return f"Operador {datos_base}, Bono de Turno: ${self.bono_turno:.2f}, Sueldo Final: ${self.calcular_sueldo()}"