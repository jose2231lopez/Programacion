from archivos import cargar_desde_json
from habitaciones import habitaciones_para
from reservaciones import *
from excepciones import *
from reportes import (
    reporte_reservaciones_activas,
    reporte_reservaciones_canceladas,
    reporte_total_personas,
    reporte_habitaciones_mas_usadas,
    reporte_general
)

def gestor_reservaciones():
    lista_reservaciones = cargar_desde_json()

    while True:
        print("======= MENÚ PRINCIPAL =======")
        print("1. Agregar reservación")
        print("2. Cancelar reservación")
        print("3. Mostrar reservaciones")
        print("4. Eliminar reservación")
        print("5. Reportes")
        print("6. Salir")
        print("================================")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                personas = int(input("¿Cuántas personas?: "))
                disponibles = habitaciones_para(personas)

                if not disponibles:
                    print("No hay habitaciones para esa cantidad.")
                    continue

                print("Habitaciones disponibles:")
                for hab, cap in disponibles.items():
                    print(f"{hab} (capacidad {cap})")

                habitacion = input("Seleccione habitación: ")

                agregar_reservacion(lista_reservaciones, habitacion, personas)

            elif opcion == "2":
                mostrar_reservaciones(lista_reservaciones)
                indice = int(input("Índice a cancelar: "))
                cancelar_reservacion(lista_reservaciones, indice)

            elif opcion == "3":
                mostrar_reservaciones(lista_reservaciones)

            elif opcion == "4":
                mostrar_reservaciones(lista_reservaciones)
                indice = int(input("Índice a eliminar: "))
                eliminar_reservacion(lista_reservaciones, indice)

            elif opcion == "5":
                mostrar_menu_reportes(lista_reservaciones)


            elif opcion == "6":
                print("Saliendo...")
                break
            

            else:
                print("Opción no válida.\n")

        except Exception as e:
            print("ERROR:", e)


def mostrar_menu_reportes(lista_reservaciones):
    while True:
        print("\n======= MENÚ DE REPORTES =======")
        print("1. Reservaciones activas")
        print("2. Reservaciones canceladas")
        print("3. Total de personas alojadas")
        print("4. Habitaciones más usadas")
        print("5. Reporte general del hotel")
        print("6. Volver al menú principal")
        print("================================")

        opcion = input("Seleccione una opción de reporte: ")

        if opcion == "1":
            reporte_reservaciones_activas(lista_reservaciones)

        elif opcion == "2":
            reporte_reservaciones_canceladas(lista_reservaciones)

        elif opcion == "3":
            reporte_total_personas(lista_reservaciones)

        elif opcion == "4":
            reporte_habitaciones_mas_usadas(lista_reservaciones)

        elif opcion == "5":
            reporte_general(lista_reservaciones)

        elif opcion == "6":
            break

        else:
            print("Opción no válida.\n")
