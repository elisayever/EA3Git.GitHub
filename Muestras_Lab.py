#Lista de muestras
muestras_lab = []

def registrar_muestra():
    codigo = input("Ingrese código de la muestra: ").strip().upper()
    paciente = input("Ingrese nombre del paciente: ").strip().title()
    temperatura = float(input("Ingrese temperatura de la muestra (°C): "))

    # Cadena de frio (Validacion)
    if temperatura < 2 or temperatura > 8:
        estado = "RECHAZADA"
    else:
        estado = "PENDIENTE"

    registro = f"{codigo} - {paciente} - {estado}"
    muestras_lab.append(registro)
    print(f"Muestra registrada: {registro}\n")

def buscar_muestra():
    codigo = input("Ingrese código de la muestra a buscar: ").strip().upper()
    encontrada = False

    for i, muestra in enumerate(muestras_lab):
        if muestra.startswith(codigo):
            print(f"Muestra encontrada: {muestra}")
            encontrada = True

            print("1. Actualizar estado")
            print("2. Desechar muestra")
            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                nuevo_estado = input("Ingrese nuevo estado: ").strip().upper()
                partes = muestra.split(" - ")
                partes[2] = nuevo_estado
                muestras_lab[i] = " - ".join(partes)
                print(f"Estado actualizado: {muestras_lab[i]}\n")
            elif opcion == "2":
                muestras_lab.pop(i)
                print("Muestra eliminada.\n")
            break

    if not encontrada:
        print("El código no existe.\n")

# Inicio bucle
while True:
    print("=== Sistema de Gestión de Muestras Biomédicas ===")
    print("1. Registrar nueva muestra")
    print("2. Buscar y gestionar muestra")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_muestra()
    elif opcion == "2":
        buscar_muestra()
    elif opcion == "3":
        print("Finalizando sistema. ¡Éxito en la evaluación!")
        break
    else:
        print("Opción inválida.\n")
