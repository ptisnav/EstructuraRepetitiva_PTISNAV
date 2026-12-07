# Ejercicio 10: Tablas de multiplicar del 1 al 5

for tabla in range(1, 6):

    print("Tabla del", tabla)

    for i in range(1, 11):

        resultado = tabla * i

        print(tabla, "x", i, "=", resultado)

    print()