# Ejercicio 20: Mostrar los N primeros números primos

cantidad = int(input("¿Cuántos números primos quieres mostrar? "))

while cantidad < 0:
    print("La cantidad no puede ser negativa.")
    cantidad = int(input("¿Cuántos números primos quieres mostrar? "))

numero = 2
encontrados = 0

while encontrados < cantidad:

    es_primo = True
    divisor = 2

    while divisor * divisor <= numero and es_primo == True:

        if numero % divisor == 0:

            es_primo = False

        else:

            divisor = divisor + 1

    if es_primo == True:

        print(numero, end=" ")

        encontrados = encontrados + 1

    numero = numero + 1

print()