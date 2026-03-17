class Empleado:
    def __init__(self, nombre, id_empleado, sueldo_base):
        self.nombre = nombre
        self.id_empleado = id_empleado
        self.sueldo_base = sueldo_base

    def calcular_sueldo(self) -> float:
        return self.sueldo_base

    def mostrar_datos(self):
        return f"ID: {self.id_empleado}, Nombre: {self.nombre}, Sueldo Base: ${self.sueldo_base}"