from typing import Any, Dict, List, Optional

def bubble_sort_nomina(registros: List[Dict[str, Any]], criterio: str) -> List[Dict[str, Any]]:
    lista: List[Dict[str, Any]] = [r.copy() for r in registros]
    n: int = len(lista)
    for i in range(n):
        hubo_cambio: bool = False
        for j in range(0, n - i - 1):
            if _debe_intercambiar(lista[j], lista[j + 1], criterio):
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                hubo_cambio = True
        if not hubo_cambio:
            break
    return lista

def _debe_intercambiar(a: Dict[str, Any], b: Dict[str, Any], criterio: str) -> bool:
    if criterio == "a":
        clave_a = (a["apellido_paterno"].lower(), a["nombres"].lower(), a["asiento"])
        clave_b = (b["apellido_paterno"].lower(), b["nombres"].lower(), b["asiento"])
    elif criterio == "b":
        clave_a = (a["nombres"].lower(), a["apellido_paterno"].lower(), a["asiento"])
        clave_b = (b["nombres"].lower(), b["apellido_paterno"].lower(), b["asiento"])
    else:
        clave_a = (a["asiento"], a["pos_origen"])
        clave_b = (b["asiento"], b["pos_origen"])
    return clave_a > clave_b

def busqueda_binaria_por_id(registros: List[Dict[str, Any]], campo_id: str, objetivo: int) -> Optional[Dict[str, Any]]:
    ordenados: List[Dict[str, Any]] = sorted(registros, key=lambda x: x[campo_id])
    izquierda: int = 0
    derecha: int = len(ordenados) - 1
    while izquierda <= derecha:
        medio: int = (izquierda + derecha) // 2
        valor_medio: int = ordenados[medio][campo_id]
        if valor_medio == objetivo:
            return ordenados[medio]
        elif valor_medio < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1
    return None
