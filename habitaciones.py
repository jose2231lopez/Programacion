capacidades = {
    "101": 2,
    "102": 3,
    "103": 4,
    "201": 2,
    "202": 5,
    "203": 6
}

def habitaciones_para(personas):
    return {hab: cap for hab, cap in capacidades.items() if cap >= personas}
