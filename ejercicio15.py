# Ejercicio 15: Pagos de un producto durante 20 meses

pago = 10
total = 0

for mes in range(1, 21):

    total = total + pago

    print("Pago del mes", mes, ":", pago, "euros")

    pago = pago * 2

print("El total pagado después de los 20 meses es:", total, "euros")