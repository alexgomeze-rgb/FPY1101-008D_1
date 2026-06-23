# ==========================
# FUNCIONES DE VALIDACIÓN
# ==========================

def validar_descripcion(descripcion):
    return descripcion.strip() != ""


def validar_prioridad(prioridad):
    return prioridad.isdigit() and 1 <= int(prioridad) <= 10


def validar_tiempo(tiempo):
    try:
        return float(tiempo) > 0
    except:
        return False


# ==========================
# FUNCIONES DEL MENÚ
# ==========================

def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar tarea")
    print("2. Buscar tarea")
    print("3. Eliminar tarea")
    print("4. Actualizar estado")
    print("5. Mostrar tareas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opción entre 1 y 6.")
        except:
            print("Debe ingresar un número válido.")


# ==========================
# FUNCIONES DE TAREAS
# ==========================

def agregar_tarea(lista):
    descripcion = input("Ingrese descripción: ")

    if not validar_descripcion(descripcion):
        print("Error: La descripción no puede estar vacía.")
        return

    prioridad = input("Ingrese prioridad (1-10): ")

    if not validar_prioridad(prioridad):
        print("Error: La prioridad debe ser un entero entre 1 y 10.")
        return

    tiempo = input("Ingrese tiempo estimado (horas): ")

    if not validar_tiempo(tiempo):
        print("Error: El tiempo estimado debe ser mayor que cero.")
        return

    tarea = {
        "descripcion": descripcion,
        "prioridad": int(prioridad),
        "tiempo_estimado": float(tiempo),
        "completada": False
    }

    lista.append(tarea)
    print("Tarea registrada correctamente.")


def buscar_tarea(lista, descripcion):
    for i in range(len(lista)):
        if lista[i]["descripcion"] == descripcion:
            return i
    return -1


def actualizar_estado(lista):
    for tarea in lista:
        if tarea["prioridad"] >= 5:
            tarea["completada"] = True
        else:
            tarea["completada"] = False


def mostrar_tareas(lista):
    actualizar_estado(lista)

    if len(lista) == 0:
        print("No existen tareas registradas.")
        return

    print("\n=== LISTA DE TAREAS ===")

    for tarea in lista:
        print(f"Descripción: {tarea['descripcion']}")
        print(f"Prioridad: {tarea['prioridad']}")
        print(f"Tiempo estimado: {tarea['tiempo_estimado']}")

        if tarea["completada"]:
            print("Estado: COMPLETADA")
        else:
            print("Estado: PENDIENTE")

        print("*" * 45)


# ==========================
# PROGRAMA PRINCIPAL
# ==========================

tareas = []

while True:

    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_tarea(tareas)

    elif opcion == 2:
        descripcion = input("Ingrese descripción a buscar: ")

        posicion = buscar_tarea(tareas, descripcion)

        if posicion != -1:
            print("\nTarea encontrada")
            print("Posición:", posicion)
            print(tareas[posicion])
        else:
            print("La tarea no existe.")

    elif opcion == 3:
        descripcion = input("Ingrese descripción a eliminar: ")

        posicion = buscar_tarea(tareas, descripcion)

        if posicion != -1:
            tareas.pop(posicion)
            print("Tarea eliminada correctamente.")
        else:
            print(f"La tarea '{descripcion}' no se encuentra registrada.")

    elif opcion == 4:
        actualizar_estado(tareas)
        print("Estados actualizados correctamente.")

    elif opcion == 5:
        mostrar_tareas(tareas)

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break