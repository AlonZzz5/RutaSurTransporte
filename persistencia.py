import json
import os
from typing import Any, Dict, List

DATA_DIR: str = "data"

def asegurar_directorio() -> None:
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def cargar_datos(nombre_archivo: str) -> List[Dict[str, Any]]:
    asegurar_directorio()
    ruta: str = os.path.join(DATA_DIR, nombre_archivo)
    if not os.path.exists(ruta):
        return []
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido: str = archivo.read().strip()
            if not contenido:
                return []
            return json.loads(contenido)
    except (json.JSONDecodeError, OSError):
        return []

def guardar_datos(nombre_archivo: str, datos: List[Dict[str, Any]]) -> bool:
    asegurar_directorio()
    ruta: str = os.path.join(DATA_DIR, nombre_archivo)
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
        return True
    except OSError:
        return False
