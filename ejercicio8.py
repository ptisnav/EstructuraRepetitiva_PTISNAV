# Ejercicio 8: Números dentro y fuera de un intervalo

limite_inferior = float(input("Introduce el límite inferior: "))
limite_superior = float(input("Introduce el límite superior: "))

while limite_inferior > limite_superior:

    print("El límite inferior no puede ser mayor que el superior.")

    limite_inferior = float(input("Introduce el límite inferior: "))
    limite_superior = float(input("Introduce el límite superior: "))

suma = 0
fuera = 0
hay_limite = False

numero = float(input("Introduce un número (0 para terminar): "))

while numero != 0:

    if numero > limite_inferior and numero < limite_superior:

        suma = suma + numero

    else:

        fuera = fuera + 1

        if numero == limite_inferior or numero == limite_superior:
            hay_limite = True

    numero = float(input("Introduce otro número (0 para terminar): "))

print("La suma de los números dentro del intervalo es:", suma)
print("Cantidad de números fuera del intervalo:", fuera)

if hay_limite == True:
    print("Se ha introducido algún número igual a los límites.")
else:
    print("No se ha introducido ningún número igual a los límites.")