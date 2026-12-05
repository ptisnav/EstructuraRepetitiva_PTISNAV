# Ejercicio 4: Contar números positivos, negativos y ceros

cantidad = int(input("¿Cuántos números quieres introducir? "))

while cantidad < 0:
    print("La cantidad no puede ser negativa.")
    cantidad = int(input("¿Cuántos números quieres introducir? "))

positivos = 0
negativos = 0
ceros = 0

for i in range(cantidad):

    numero = float(input("Introduce un número: "))

    if numero > 0:
        positivos = positivos + 1

    elif numero < 0:
        negativos = negativos + 1

    else:
        ceros = ceros + 1

print("Números positivos:", positivos)
print("Números negativos:", negativos)
print("Números iguales a cero:", ceros)