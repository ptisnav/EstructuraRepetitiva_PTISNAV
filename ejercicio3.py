# Ejercicio 3: Suma y media de números

suma = 0
cantidad = 0

numero = float(input("Introduce un número (0 para terminar): "))

while numero != 0:

    suma = suma + numero
    cantidad = cantidad + 1

    numero = float(input("Introduce otro número (0 para terminar): "))

print("La suma de los números es:", suma)

if cantidad > 0:
    media = suma / cantidad
    print("La media de los números es:", media)
else:
    print("No se han introducido números para calcular la media.")