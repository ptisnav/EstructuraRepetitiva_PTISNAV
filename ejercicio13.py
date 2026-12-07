# Ejercicio 13: Calcular las horas y el sueldo semanal

total_horas = 0

precio_hora = float(input("Introduce el precio por hora trabajada: "))

for dia in range(1, 7):

    horas = float(input("Introduce las horas trabajadas el día " + str(dia) + ": "))

    total_horas = total_horas + horas

sueldo = total_horas * precio_hora

print("El total de horas trabajadas es:", total_horas)
print("El sueldo semanal del empleado es:", sueldo, "euros")