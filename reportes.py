def reporte_reservaciones_activas(lista_reservaciones):
    activas = [r for r in lista_reservaciones if r["activa"]]
    print("\n==== RESERVACIONES ACTIVAS ====")
    if not activas:
        print("No hay reservaciones activas.\n")
        return

    for r in activas:
        print(f"- Habitación {r['habitacion']} | Personas: {r['total_personas']} | Integrantes: {', '.join(r['integrantes'])}")
    print()


def reporte_reservaciones_canceladas(lista_reservaciones):
    canceladas = [r for r in lista_reservaciones if not r["activa"]]
    print("\n==== RESERVACIONES CANCELADAS ====")
    if not canceladas:
        print("No hay reservaciones canceladas.\n")
        return

    for r in canceladas:
        print(f"- Habitación {r['habitacion']} | Personas: {r['total_personas']}")
    print()


def reporte_total_personas(lista_reservaciones):
    total = sum(r["total_personas"] for r in lista_reservaciones if r["activa"])
    print("\n==== TOTAL DE PERSONAS ALOJADAS ====")
    print(f"Total de personas actualmente en el hotel: {total}\n")


def reporte_habitaciones_mas_usadas(lista_reservaciones):
    contador = {}

    for r in lista_reservaciones:
        hab = r["habitacion"]
        contador[hab] = contador.get(hab, 0) + 1

    print("\n==== HABITACIONES MÁS USADAS ====")

    if not contador:
        print("No hay datos de uso todavía.\n")
        return

    ordenadas = sorted(contador.items(), key=lambda x: x[1], reverse=True)

    for hab, veces in ordenadas:
        print(f"- Habitación {hab}: utilizada {veces} vez/veces")

    print()


def reporte_general(lista_reservaciones):
    activas = sum(1 for r in lista_reservaciones if r["activa"])
    canceladas = sum(1 for r in lista_reservaciones if not r["activa"])
    total = len(lista_reservaciones)

    print("\n========== REPORTE GENERAL DEL HOTEL ==========")
    print(f"Total de reservaciones registradas: {total}")
    print(f"Reservaciones activas: {activas}")
    print(f"Reservaciones canceladas: {canceladas}")
    print("----------------------------------------------")
    print(f"Total de personas alojadas: {sum(r['total_personas'] for r in lista_reservaciones if r['activa'])}")
    print("==============================================\n")
