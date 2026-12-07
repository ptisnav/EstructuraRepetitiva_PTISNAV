# Ejercicio 16: Calcular el sueldo de N trabajadores

cantidad_trabajadores = int(input("Introduce el número de trabajadores: "))

while cantidad_trabajadores < 0:
    print("El número de trabajadores no puede ser negativo.")
    cantidad_trabajadores = int(input("Introduce el número de trabajadores: "))

precio_hora = float(input("Introduce el precio por hora trabajada: "))

total_empresa = 0

for trabajador in range(1, cantidad_trabajadores + 1):

    horas = float(input("Introduce las horas trabajadas por el trabajador " + str(trabajador) + ": "))

    sueldo = horas * precio_hora

    print("El sueldo del trabajador", trabajador, "es:", sueldo, "euros")

    total_empresa = total_empresa + sueldo

print("La empresa ha pagado un total de:", total_empresa, "euros")