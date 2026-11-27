from typing import Any, Dict, List
from colorama import Fore, Style
from persistencia import cargar_datos, guardar_datos
from algoritmos import busqueda_binaria_por_id
from entidades import generar_nuevo_id

def obtener_posicion(ciudades: List[Dict[str, Any]], id_ciudad: int) -> int:
    ciudad = busqueda_binaria_por_id(ciudades, "id_ciudad", id_ciudad)
    return ciudad["posicion"] if ciudad else -1

def calcular_tarifa(tarifa_base: float, pos_origen: int, pos_destino: int) -> int:
    segmentos_usados: int = abs(pos_destino - pos_origen)
    segmentos_no_usados: int = 5 - segmentos_usados
    factor: float = 1.0 - (0.10 * segmentos_no_usados)
    return int(round(tarifa_base * factor))

def tramos_se_superponen(o1: int, d1: int, o2: int, d2: int, sentido_norte: bool) -> bool:
    if sentido_norte:
        return max(o1, o2) < min(d1, d2)
    else:
        return min(o1, o2) > max(d1, d2)

def vender_pasaje(id_viaje: int, id_cliente: int, id_origen: int, id_destino: int, asiento: int) -> bool:
    clientes = cargar_datos("clientes.json")
    viajes = cargar_datos("viajes.json")
    buses = cargar_datos("buses.json")
    ciudades = cargar_datos("ciudades.json")
    pasajes = cargar_datos("pasajes.json")

    if not busqueda_binaria_por_id(clientes, "id_cliente", id_cliente):
        print(f"{Fore.RED}Error: Cliente no existe.{Style.RESET_ALL}")
        return False

    viaje = busqueda_binaria_por_id(viajes, "id_viaje", id_viaje)
    if not viaje:
        print(f"{Fore.RED}Error: Viaje no existe.{Style.RESET_ALL}")
        return False

    bus = busqueda_binaria_por_id(buses, "id_bus", viaje["id_bus"])
    if not bus or asiento < 1 or asiento > bus["capacidad"]:
        print(f"{Fore.RED}Error: Asiento fuera de rango (1-{bus['capacidad'] if bus else 0}).{Style.RESET_ALL}")
        return False

    pos_o: int = obtener_posicion(ciudades, id_origen)
    pos_d: int = obtener_posicion(ciudades, id_destino)
    if pos_o == -1 or pos_d == -1 or pos_o == pos_d:
        print(f"{Fore.RED}Error: Origen y destino inválidos o iguales.{Style.RESET_ALL}")
        return False

    sentido_norte: bool = (viaje["id_origen"] == 1)
    if (sentido_norte and pos_o > pos_d) or (not sentido_norte and pos_o < pos_d):
        print(f"{Fore.RED}Error: El tramo no respeta el sentido del viaje.{Style.RESET_ALL}")
        return False

    for p in pasajes:
        if p["id_viaje"] == id_viaje and p["asiento"] == asiento and p["estado"] == "VIGENTE":
            po_ex: int = obtener_posicion(ciudades, p["id_origen"])
            pd_ex: int = obtener_posicion(ciudades, p["id_destino"])
            if tramos_se_superponen(pos_o, pos_d, po_ex, pd_ex, sentido_norte):
                print(f"{Fore.RED}Error: Asiento {asiento} ocupado en tramo superpuesto.{Style.RESET_ALL}")
                return False

    valor: int = calcular_tarifa(viaje["tarifa_base"], pos_o, pos_d)
    nuevo: Dict[str, Any] = {
        "id_pasaje": generar_nuevo_id(pasajes, "id_pasaje"),
        "id_viaje": id_viaje,
        "id_cliente": id_cliente,
        "id_origen": id_origen,
        "id_destino": id_destino,
        "asiento": asiento,
        "valor": valor,
        "estado": "VIGENTE",
    }
    pasajes.append(nuevo)
    guardar_datos("pasajes.json", pasajes)
    print(f"{Fore.GREEN}Pasaje #{nuevo['id_pasaje']} vendido. Valor: ${valor:,} CLP.{Style.RESET_ALL}")
    return True

def anular_pasaje(id_pasaje: int) -> bool:
    pasajes: List[Dict[str, Any]] = cargar_datos("pasajes.json")
    for p in pasajes:
        if p["id_pasaje"] == id_pasaje:
            if p["estado"] == "ANULADO":
                print(f"{Fore.YELLOW}Advertencia: El pasaje #{id_pasaje} ya estaba anulado.{Style.RESET_ALL}")
                return False
            p["estado"] = "ANULADO"
            guardar_datos("pasajes.json", pasajes)
            print(f"{Fore.GREEN}Pasaje #{id_pasaje} anulado. Asiento liberado en su tramo.{Style.RESET_ALL}")
            return True
    print(f"{Fore.RED}Error: Pasaje #{id_pasaje} no encontrado.{Style.RESET_ALL}")
    return False

