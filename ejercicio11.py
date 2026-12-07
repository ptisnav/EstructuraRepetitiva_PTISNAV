# Ejercicio 11: Comprobar si un número es primo

numero = int(input("Introduce un número entero: "))

es_primo = True

if numero < 2:
    es_primo = False

else:

    divisor = 2

    while divisor * divisor <= numero and es_primo == True:

        if numero % divisor == 0:
            es_primo = False

        else:
            divisor = divisor + 1

if es_primo == True:
    print("El número", numero, "es primo.")

else:
    print("El número", numero, "no es primo.")