from typing import Any, Dict, List
from colorama import Fore, Style
from persistencia import cargar_datos
from algoritmos import busqueda_binaria_por_id, bubble_sort_nomina
from pasajes import obtener_posicion, tramos_se_superponen

def mostrar_nomina_viaje(id_viaje: int, criterio_orden: str) -> None:
    viajes = cargar_datos("viajes.json")
    viaje = busqueda_binaria_por_id(viajes, "id_viaje", id_viaje)
    if not viaje:
        print(f"{Fore.RED}Error: Viaje no encontrado.{Style.RESET_ALL}")
    return

    clientes = cargar_datos("clientes.json")
    ciudades = cargar_datos("ciudades.json")
    pasajes = cargar_datos("pasajes.json")

    filas: List[Dict[str, Any]] = []
    for p in pasajes:
        if p["id_viaje"] == id_viaje and p["estado"] == "VIGENTE":
            cli = busqueda_binaria_por_id(clientes, "id_cliente", p["id_cliente"])
            orig = busqueda_binaria_por_id(ciudades, "id_ciudad", p["id_origen"])
            dest = busqueda_binaria_por_id(ciudades, "id_ciudad", p["id_destino"])
            if cli and orig and dest:
                filas.append({
                    "asiento": p["asiento"],
                    "apellido_paterno": cli["apellido_paterno"],
                    "apellido_materno": cli["apellido_materno"],
                    "nombres": cli["nombres"],
                    "origen": orig["nombre"],
                    "destino": dest["nombre"],
                    "pos_origen": orig["posicion"],
                })

    ordenadas = bubble_sort_nomina(filas, criterio_orden)
    print(f"\n{Fore.CYAN}=== NÓMINA DE PASAJEROS - VIAJE #{id_viaje} ==={Style.RESET_ALL}")
    if not ordenadas:
        print(f"{Fore.YELLOW}Sin pasajeros vigentes.{Style.RESET_ALL}")
        return
    for f in ordenadas:
        print(f"Asiento {f['asiento']:02d} | {f['apellido_paterno']} {f['apellido_materno']}, {f['nombres']} | {f['origen']} -> {f['destino']}")

def reporte_recaudacion_y_ocupacion(id_viaje: int, id_origen: int, id_destino: int) -> None:
    viajes = cargar_datos("viajes.json")
    viaje = busqueda_binaria_por_id(viajes, "id_viaje", id_viaje)
    if not viaje:
        print(f"{Fore.RED}Error: Viaje no encontrado.{Style.RESET_ALL}")
        return
    buses = cargar_datos("buses.json")
    bus = busqueda_binaria_por_id(buses, "id_bus", viaje["id_bus"])
    ciudades = cargar_datos("ciudades.json")
    pasajes = cargar_datos("pasajes.json")

    recaudacion: int = sum(p["valor"] for p in pasajes if p["id_viaje"] == id_viaje and p["estado"] == "VIGENTE")
    print(f"\n{Fore.CYAN}Recaudación vigente Viaje #{id_viaje}: ${recaudacion:,} CLP{Style.RESET_ALL}")

    pos_o = obtener_posicion(ciudades, id_origen)
    pos_d = obtener_posicion(ciudades, id_destino)
    sentido_norte = (viaje["id_origen"] == 1)
    ocupados: set[int] = set()

    for p in pasajes:
        if p["id_viaje"] == id_viaje and p["estado"] == "VIGENTE":
            po = obtener_posicion(ciudades, p["id_origen"])
            pd = obtener_posicion(ciudades, p["id_destino"])
            if tramos_se_superponen(pos_o, pos_d, po, pd, sentido_norte):
                ocupados.add(p["asiento"])

    capacidad: int = bus["capacidad"] if bus else 0
    disponibles: List[int] = [a for a in range(1, capacidad + 1) if a not in ocupados]
    print(f"{Fore.GREEN}Asientos disponibles en tramo: {disponibles}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Asientos ocupados en tramo: {sorted(list(ocupados))}{Style.RESET_ALL}")

