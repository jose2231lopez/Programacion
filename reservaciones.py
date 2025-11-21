from excepciones import *
from archivos import guardar_en_json
from habitaciones import capacidades

def validar_reservacion(lista_reservaciones, habitacion, personas):
    if habitacion not in capacidades:
        raise DatosInvalidos("La habitación no existe.")

    if personas > capacidades[habitacion]:
        raise CapacidadInsuficiente(
            f"La habitación {habitacion} solo admite {capacidades[habitacion]} personas."
        )

    for r in lista_reservaciones:
        if r["habitacion"] == habitacion and r["activa"]:
            raise HabitacionOcupada(f"La habitación {habitacion} ya está ocupada.")


def agregar_reservacion(lista_reservaciones, habitacion, personas):
    validar_reservacion(lista_reservaciones, habitacion, personas)

    lista_integrantes = []
    print("\n--- Registro de integrantes ---")
    for i in range(personas):
        nombre = input(f"Nombre de la persona #{i+1}: ").strip()
        if not nombre:
            raise DatosInvalidos("El nombre no puede estar vacío.")
        lista_integrantes.append(nombre)

    reservacion = {
        "habitacion": habitacion,
        "integrantes": lista_integrantes,
        "total_personas": personas,
        "activa": True
    }

    lista_reservaciones.append(reservacion)
    guardar_en_json(lista_reservaciones)
    print("\nReservación agregada correctamente.\n")


def mostrar_reservaciones(lista_reservaciones):
    if not lista_reservaciones:
        print("No hay reservaciones.\n")
        return

    print("\n========== LISTA DE RESERVACIONES ==========")
    for i, reservacion in enumerate(lista_reservaciones):
        estado = "Activa" if reservacion["activa"] else "Cancelada"
        personas = ", ".join(reservacion["integrantes"])
        print(f"{i}. Hab: {reservacion['habitacion']} | {estado} | {personas}")
    print("============================================\n")


def cancelar_reservacion(lista_reservaciones, indice):
    lista_reservaciones[indice]["activa"] = False
    guardar_en_json(lista_reservaciones)


def eliminar_reservacion(lista_reservaciones, indice):
    lista_reservaciones.pop(indice)
    guardar_en_json(lista_reservaciones)
