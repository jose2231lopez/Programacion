import json

def guardar_en_json(lista_reservaciones, archivo="reservaciones.json"):
    with open(archivo, "w") as f:
        json.dump(lista_reservaciones, f, indent=4)

def cargar_desde_json(archivo="reservaciones.json"):
    try:
        with open(archivo, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
