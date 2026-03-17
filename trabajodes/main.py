from entidades.operador import Operador
from entidades.ingeniero import Ingeniero
from entidades.empleado import Empleado

try:
        print("--- Datos del Ingeniero ---")
        nombre_ing = str(input("Nombre del ingeniero: "))
        id_ing = int(input("ID del empleado: "))
        sueldo_ing = float(input("Sueldo base: $"))
        vale_gas = float(input("Monto del vale de gasolina: $"))
        
        ingeniero1 = Ingeniero(nombre_ing, id_ing, sueldo_ing, vale_gas)

        print("--- Datos del Operador ---")
        nombre_op = str(input("Nombre del operador: "))
        id_op = int(input("ID del empleado: "))
        sueldo_op = float(input("Sueldo base: $"))
        bono_turno = float(input("Bono de turno: $"))
        
        operador1 = Operador(nombre_op, id_op, sueldo_op, bono_turno)


        print("--------------------------------------------------")
        print("               REPORTE DE NÓMINA                  ")
        print("--------------------------------------------------")
        
        print(ingeniero1.mostrar_datos())
        print("-----------------------------")
        print(operador1.mostrar_datos())

except ValueError:
    print('no se permite ese tipo de valor, porfavor introdusca solo valores nùmericos enteros')
except ZeroDivisionError:
    print('como lo hiciste ._.')