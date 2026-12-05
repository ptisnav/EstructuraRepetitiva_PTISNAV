# Ejercicio 1: Calcular el factorial de un número

numero = int(input("Introduce un número entero: "))

while numero < 0:
    print("Error: el número no puede ser negativo.")
    numero = int(input("Introduce un número entero: "))

factorial = 1

for i in range(1, numero + 1):
    factorial = factorial * i

print("El factorial de", numero, "es:", factorial)