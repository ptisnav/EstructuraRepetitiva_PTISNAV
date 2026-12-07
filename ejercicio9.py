# Ejercicio 9: Calcular una potencia sin utilizar el operador de potencia

base = float(input("Introduce la base: "))
exponente = int(input("Introduce un exponente positivo: "))

while exponente <= 0:
    print("El exponente debe ser un entero positivo.")
    exponente = int(input("Introduce un exponente positivo: "))

resultado = 1

for i in range(exponente):
    resultado = resultado * base

print("El resultado de la potencia es:", resultado)