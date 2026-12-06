"""Menú de los dos ejercicios académicos de Jorge Leonardo Rojas."""

from src.autoclave_jorge import simular_autoclave
from src.tuf2000m_jorge import consultar_registro


def main():
    print("PROYECTO ACADÉMICO - GRUPO 57 - JORGE ROJAS")
    while True:
        print("\n1. Simular autoclave")
        print("2. Consultar registro TUF-2000M")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            break
        if opcion == "1":
            registros = simular_autoclave()
            for muestra, temperatura, estado in registros:
                print(f"{muestra}: {temperatura:.1f} °C - {estado}")
        elif opcion == "2":
            direccion = input("Dirección (0x01, 0x03, 0x09): ")
            registro = consultar_registro(direccion)
            print(registro if registro else "Registro no encontrado")
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
