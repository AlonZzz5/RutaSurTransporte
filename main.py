from colorama import init, Fore, Style
from entidades import inicializar_ciudades, registrar_cliente, registrar_bus, programar_viaje
from pasajes import vender_pasaje, anular_pasaje
from reportes import mostrar_nomina_viaje, reporte_recaudacion_y_ocupacion
from persistencia import cargar_datos

def menu_principal() -> None:
    init(autoreset=True)
    inicializar_ciudades()
    
    while True:
        print(f"\n{Fore.BLUE}{Style.BRIGHT}=== RUTASUR TRANSPORTES ==={Style.RESET_ALL}")
        print("1. Registrar cliente")
        print("2. Registrar bus")
        print("3. Ver ciudades")
        print("4. Programar viaje")
        print("5. Vender pasaje")
        print("6. Anular pasaje")
        print("7. Nómina ordenada de pasajeros")
        print("8. Reporte recaudación y ocupación por tramo")
        print("9. Listados generales (clientes, buses, viajes)")
        print("0. Salir")

        opcion: str = input(f"{Fore.CYAN}Seleccione una opción: {Style.RESET_ALL}").strip()
        try:
            if opcion == "1":
                registrar_cliente(
                    input("RUT: "), input("Nombres: "), input("Apellido Paterno: "),
                    input("Apellido Materno: "), input("Contacto: ")
                )
            elif opcion == "2":
                registrar_bus(input("Patente: "), int(input("Capacidad: ")))
            elif opcion == "3":
                for c in cargar_datos("ciudades.json"):
                    print(f"ID {c['id_ciudad']}: {c['nombre']} (Posición {c['posicion']})")
            elif opcion == "4":
                programar_viaje(
                    int(input("ID Bus: ")), input("Fecha (YYYY-MM-DD): "), input("Hora (HH:MM): "),
                    int(input("ID Origen (1=Concepción, 6=Santiago): ")),
                    int(input("ID Destino (1=Concepción, 6=Santiago): ")),
                    float(input("Tarifa base: "))
                )
            elif opcion == "5":
                vender_pasaje(
                    int(input("ID Viaje: ")), int(input("ID Cliente: ")),
                    int(input("ID Origen: ")), int(input("ID Destino: ")), int(input("Asiento: "))
                )
            elif opcion == "6":
                anular_pasaje(int(input("ID Pasaje a anular: ")))
            elif opcion == "7":
                mostrar_nomina_viaje(
                    int(input("ID Viaje: ")),
                    input("Ordenar por (a=Ap. Paterno, b=Nombres, c=Asiento): ").strip().lower()
                )
            elif opcion == "8":
                reporte_recaudacion_y_ocupacion(
                    int(input("ID Viaje: ")), int(input("ID Origen tramo: ")), int(input("ID Destino tramo: "))
                )
            elif opcion == "9":
                print(f"{Fore.CYAN}--- CLIENTES ---{Style.RESET_ALL}", cargar_datos("clientes.json"))
                print(f"{Fore.CYAN}--- BUSES ---{Style.RESET_ALL}", cargar_datos("buses.json"))
                print(f"{Fore.CYAN}--- VIAJES ---{Style.RESET_ALL}", cargar_datos("viajes.json"))
            elif opcion == "0":
                print(f"{Fore.GREEN}Saliendo del sistema...{Style.RESET_ALL}")
                break
            else:
                print(f"{Fore.YELLOW}Opción inválida.{Style.RESET_ALL}")
        except ValueError:
            print(f"{Fore.RED}Error de entrada: Se esperaba un valor numérico.{Style.RESET_ALL}")

if __name__ == "__main__":
    menu_principal()

