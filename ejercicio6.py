# Ejercicio 6: Mostrar los números pares entre dos números

numero1 = int(input("Introduce el primer número: "))
numero2 = int(input("Introduce el segundo número: "))

if numero1 > numero2:
    auxiliar = numero1
    numero1 = numero2
    numero2 = auxiliar

if numero1 % 2 != 0:
    numero1 = numero1 + 1

for numero in range(numero1, numero2 + 1, 2):
    print(numero)