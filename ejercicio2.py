# Ejercicio 2: Juego de adivinar un número

import random

numero_secreto = random.randint(1, 100)

intentos = 0
acertado = False

while intentos < 10 and acertado == False:

    numero = int(input("Introduce un número del 1 al 100: "))

    intentos = intentos + 1

    if numero == numero_secreto:
        acertado = True
        print("¡Enhorabuena! Has acertado el número.")
        print("Lo has conseguido en", intentos, "intentos.")

    elif numero < numero_secreto:
        print("El número que buscas es mayor.")

    else:
        print("El número que buscas es menor.")

    if acertado == False:
        print("Te quedan", 10 - intentos, "intentos.")

if acertado == False:
    print("Has agotado todos los intentos.")
    print("El número era:", numero_secreto)