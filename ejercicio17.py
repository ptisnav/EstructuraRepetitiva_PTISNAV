# Ejercicio 17: Calcular el sueldo según los días trabajados

cantidad_trabajadores = int(input("Introduce el número de trabajadores: "))

while cantidad_trabajadores < 0:
    print("El número de trabajadores no puede ser negativo.")
    cantidad_trabajadores = int(input("Introduce el número de trabajadores: "))

precio_hora = float(input("Introduce el precio por hora trabajada: "))

total_empresa = 0

for trabajador in range(1, cantidad_trabajadores + 1):

    dias_trabajados = int(input("Introduce los días trabajados por el empleado " + str(trabajador) + ": "))

    while dias_trabajados < 0:
        print("Los días trabajados no pueden ser negativos.")
        dias_trabajados = int(input("Introduce los días trabajados: "))

    total_horas = 0

    for dia in range(1, dias_trabajados + 1):

        horas = float(input("Introduce las horas trabajadas el día " + str(dia) + ": "))

        total_horas = total_horas + horas

    sueldo = total_horas * precio_hora

    print("El sueldo del trabajador", trabajador, "es:", sueldo, "euros")

    total_empresa = total_empresa + sueldo

print("El total pagado por la empresa es:", total_empresa, "euros")