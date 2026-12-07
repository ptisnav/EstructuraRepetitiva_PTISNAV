# Ejercicio 18: Crear un cronómetro

import time

duracion = int(input("¿Durante cuántos segundos quieres que funcione el cronómetro? "))

while duracion < 0:
    print("La duración no puede ser negativa.")
    duracion = int(input("Introduce los segundos: "))

horas = 0
minutos = 0
segundos = 0

for i in range(duracion + 1):

    print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")

    if i < duracion:

        time.sleep(1)

        segundos = segundos + 1

        if segundos == 60:

            segundos = 0
            minutos = minutos + 1

        if minutos == 60:

            minutos = 0
            horas = horas + 1