from datetime import datetime
from typing import Any, Dict, List
from colorama import Fore, Style
from persistencia import cargar_datos, guardar_datos
from algoritmos import busqueda_binaria_por_id

CIUDADES_BASE: List[Dict[str, Any]] = [
    {"id_ciudad": 1, "nombre": "Concepción", "posicion": 0},
    {"id_ciudad": 2, "nombre": "Chillán", "posicion": 1},
    {"id_ciudad": 3, "nombre": "Linares", "posicion": 2},
    {"id_ciudad": 4, "nombre": "Talca", "posicion": 3},
    {"id_ciudad": 5, "nombre": "Rancagua", "posicion": 4},
    {"id_ciudad": 6, "nombre": "Santiago", "posicion": 5},
]

def inicializar_ciudades() -> List[Dict[str, Any]]:
    ciudades: List[Dict[str, Any]] = cargar_datos("ciudades.json")
    if not ciudades:
        guardar_datos("ciudades.json", CIUDADES_BASE)
        return CIUDADES_BASE
    return ciudades

def generar_nuevo_id(registros: List[Dict[str, Any]], campo_id: str) -> int:
    if not registros:
        return 1
    return max(r[campo_id] for r in registros) + 1

def registrar_cliente(rut: str, nombres: str, ap_paterno: str, ap_materno: str, contacto: str) -> bool:
    if not all([rut.strip(), nombres.strip(), ap_paterno.strip(), ap_materno.strip(), contacto.strip()]):
        print(f"{Fore.RED}Error: Todos los campos del cliente son obligatorios.{Style.RESET_ALL}")
        return False
    clientes: List[Dict[str, Any]] = cargar_datos("clientes.json")
    if any(c["rut"].lower() == rut.strip().lower() for c in clientes):
        print(f"{Fore.RED}Error: Ya existe un cliente con el RUT {rut}.{Style.RESET_ALL}")
        return False
    nuevo: Dict[str, Any] = {
        "id_cliente": generar_nuevo_id(clientes, "id_cliente"),
        "rut": rut.strip(),
        "nombres": nombres.strip(),
        "apellido_paterno": ap_paterno.strip(),
        "apellido_materno": ap_materno.strip(),
        "contacto": contacto.strip(),
    }
    clientes.append(nuevo)
    guardar_datos("clientes.json", clientes)
    print(f"{Fore.GREEN}Cliente registrado con ID {nuevo['id_cliente']}.{Style.RESET_ALL}")
    return True

def registrar_bus(patente: str, capacidad: int) -> bool:
    if not patente.strip() or capacidad <= 0:
        print(f"{Fore.RED}Error: Patente inválida o capacidad no positiva.{Style.RESET_ALL}")
        return False
    buses: List[Dict[str, Any]] = cargar_datos("buses.json")
    if any(b["patente"].upper() == patente.strip().upper() for b in buses):
        print(f"{Fore.RED}Error: Patente duplicada.{Style.RESET_ALL}")
        return False
    nuevo: Dict[str, Any] = {
        "id_bus": generar_nuevo_id(buses, "id_bus"),
        "patente": patente.strip().upper(),
        "capacidad": capacidad,
        "estado": "Disponible",
    }
    buses.append(nuevo)
    guardar_datos("buses.json", buses)
    print(f"{Fore.GREEN}Bus registrado con ID {nuevo['id_bus']}.{Style.RESET_ALL}")
    return True

def programar_viaje(id_bus: int, fecha: str, hora: str, id_origen: int, id_destino: int, tarifa_base: float) -> bool:
    try:
        datetime.strptime(fecha.strip(), "%Y-%m-%d")
        datetime.strptime(hora.strip(), "%H:%M")
    except ValueError:
        print(f"{Fore.RED}Error: Formato de fecha (YYYY-MM-DD) u hora (HH:MM) inválido.{Style.RESET_ALL}")
        return False

    buses: List[Dict[str, Any]] = cargar_datos("buses.json")
    bus = busqueda_binaria_por_id(buses, "id_bus", id_bus)
    if not bus or bus["estado"] != "Disponible":
        print(f"{Fore.RED}Error: Bus no encontrado o no disponible.{Style.RESET_ALL}")
        return False
    if {id_origen, id_destino} != {1, 6} or tarifa_base <= 0:
        print(f"{Fore.RED}Error: Los viajes solo pueden ser Concepción-Santiago o Santiago-Concepción.{Style.RESET_ALL}")
        return False
    viajes: List[Dict[str, Any]] = cargar_datos("viajes.json")
    nuevo: Dict[str, Any] = {
        "id_viaje": generar_nuevo_id(viajes, "id_viaje"),
        "id_bus": id_bus,
        "fecha": fecha.strip(),
        "hora": hora.strip(),
        "id_origen": id_origen,
        "id_destino": id_destino,
        "tarifa_base": tarifa_base,
    }
    viajes.append(nuevo)
    guardar_datos("viajes.json", viajes)
    print(f"{Fore.GREEN}Viaje programado con ID {nuevo['id_viaje']}.{Style.RESET_ALL}")
    return True