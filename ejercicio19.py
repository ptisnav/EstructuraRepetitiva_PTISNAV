# Ejercicio 19: Crear un menú repetitivo

while True:

    print("------ MENÚ PRINCIPAL ------")
    print("1. Saludar")
    print("2. Mostrar un mensaje")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":

        print("¡Hola! Bienvenido al programa.")

    elif opcion == "2":

        print("Este es un ejemplo de menú en Python.")

    elif opcion == "3":

        print("Has seleccionado salir.")
        break

    else:

        print("Opción no válida. Inténtalo de nuevo.")

print("Programa finalizado.")