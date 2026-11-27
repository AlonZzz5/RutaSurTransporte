# RutaSur Transportes - Sistema de Gestión de Pasajes Interurbanos

Aplicación de consola desarrollada en Python para la asignatura de **Estructuras de Datos (UTFSM)** que administra clientes, buses, viajes y venta de pasajes con reutilización de asientos por tramos no superpuestos.

## Integrante
* Omar Muñoz

## Instalación y Ejecución
```bash
git clone https://github.com
cd rutasur-transportes
pip install -r requirements.txt
python main.py
```

## Organización del Proyecto
* `main.py`: Menú principal interactivo en consola con `colorama`.
* `persistencia.py`: Lectura y escritura segura de archivos JSON en `data/`.
* `entidades.py`: Gestión de clientes, buses, ciudades y viajes.
* `pasajes.py`: Lógica de venta de pasajes, cálculo automático de tarifas y validación de superposición de tramos.
* `algoritmos.py`: Implementación de **Bubble Sort** y **Búsqueda Binaria**.
* `reportes.py`: Generación de nóminas ordenadas, recaudación vigente y ocupación de asientos por tramo.

## Estructuras de Datos y Algoritmos Utilizados
1. **Bubble Sort (`bubble_sort_nomina` en `algoritmos.py`):** Ordena dinámicamente la nómina de pasajeros vigente por apellido paterno, nombre o número de asiento (resolviendo empates mediante criterios secundarios) sobre una copia en memoria sin alterar el orden persistido en disco.
2. **Búsqueda Binaria (`busqueda_binaria_por_id` en `algoritmos.py`):** Valida la existencia de entidades relacionadas por identificador único (`id_cliente`, `id_bus`, `id_viaje`, `id_ciudad`) en tiempo $O(\log n)$.

## Evidencia de Ejecución de Casos de Prueba
* **Reutilización de asiento 12 (Viaje 1):** Concepción -> Chillán ($6.000), Chillán -> Talca ($7.000), Talca -> Santiago ($7.000) permitidos; tramo superpuesto Chillán -> Talca en asiento 12 rechazado.
* **Anulación y recaudación (Viaje 1):** Pasaje #4 ($8.000, asiento 5) anulado; recaudación vigente = $20.000 CLP y asiento 5 liberado en el tramo.
