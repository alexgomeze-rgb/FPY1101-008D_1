# Sistema de Gestión de Citas Médicas

# Variables iniciales
citas_disponibles = 40
historial_citas = 0

print("¡Bienvenido al sistema de gestión de citas de la Clínica San Lucas!")

# Menú principal
while True:

    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Citas disponibles")
    print("2. Programar cita")
    print("3. Cancelar cita")
    print("4. Historial de citas")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    # Opción 1
    if opcion == "1":

        print(f"\nCitas disponibles actualmente: {citas_disponibles}")

    # Opción 2
    elif opcion == "2":

        try:
            cantidad = int(input("Ingrese la cantidad de citas a programar: "))

            # Validaciones
            if cantidad <= 0:
                print("Debe ingresar una cantidad mayor a 0.")

            elif cantidad > citas_disponibles:
                print("No hay suficientes citas disponibles.")

            else:
                citas_disponibles -= cantidad
                historial_citas += cantidad

                print(f"Se programaron {cantidad} citas correctamente.")

        except:
            print("Error: debe ingresar un número entero válido.")

    # Opción 3
    elif opcion == "3":

        try:
            cantidad = int(input("Ingrese la cantidad de citas a cancelar: "))

            # Validaciones
            if cantidad <= 0:
                print("Debe ingresar una cantidad mayor a 0.")

            elif citas_disponibles + cantidad > 40:
                print("No se pueden cancelar más citas de las existentes.")

            else:
                citas_disponibles += cantidad
                historial_citas -= cantidad

                print(f"Se cancelaron {cantidad} citas correctamente.")

        except:
            print("Error: debe ingresar un número entero válido.")

    # Opción 4
    elif opcion == "4":

        print(f"\nTotal de citas realizadas durante la sesión: {historial_citas}")

    # Opción 5
    elif opcion == "5":

        print("\nGracias por utilizar nuestro software, hasta la próxima.")
        break

    # Opción inválida
    else:
        print("Opción inválida. Intente nuevamente.")