# Ejercicio 12: Calcular el ahorro anual

total_ahorrado = 0

for mes in range(1, 13):

    deposito = float(input("Introduce el dinero depositado en el mes " + str(mes) + ": "))

    total_ahorrado = total_ahorrado + deposito

    print("Ahorro acumulado hasta el mes", mes, ":", total_ahorrado, "euros")

print("El ahorro total durante el año es:", total_ahorrado, "euros")