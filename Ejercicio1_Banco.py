#Ejercicio 1

# Contadores
gerentes = 0
analistas = 0

# Validar cantidad de ejecutivos
while True:
    try:
        cantidad = int(input("Ingrese la cantidad de ejecutivos a registrar: "))

        if cantidad > 0:
            break
        else:
            print("¡Transacción inválida! Ingresa un entero positivo para continuar.")

    except:
        print("¡Transacción inválida! Ingresa un entero positivo para continuar.")


# Registro de ejecutivos
for i in range(cantidad):

    print(f"\n--- Registro Ejecutivo {i + 1} ---")

    # Validar código empleado
    while True:
        codigo = input("Ingrese código del empleado: ")

        if len(codigo) >= 6 and " " not in codigo:
            break
        else:
            print("Código inválido. Debe tener al menos 6 caracteres y no contener espacios.")

    # Validar antigüedad laboral
    while True:
        try:
            antiguedad = int(input("Ingrese años de antigüedad laboral: "))

            if antiguedad > 0:
                break
            else:
                print("¡Error financiero! Ingresa un número entero positivo para la antigüedad.")

        except:
            print("¡Error financiero! Ingresa un número entero positivo para la antigüedad.")

    # Clasificación del ejecutivo
    if antiguedad > 3:
        print("Clasificación: Gerente Ejecutivo")
        gerentes += 1
    else:
        print("Clasificación: Analista Financiero")
        analistas += 1


# Resumen final
print("\n===== RESUMEN FINAL =====")
print(f"Total Gerentes Ejecutivos: {gerentes}")
print(f"Total Analistas Financieros: {analistas}")

print(f"\n¡El banco cuenta con {gerentes} Gerentes Ejecutivos y "
      f"{analistas} Analistas Financieros! ¡Operaciones autorizadas!")