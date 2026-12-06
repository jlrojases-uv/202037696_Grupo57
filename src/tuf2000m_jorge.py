"""Consulta académica de registros del medidor TUF-2000M.

Adaptación modular del script aportado por Jorge Leonardo Rojas Estrada.
Las direcciones y multiplicadores provienen del ejercicio compartido.
"""

MAX_CONSULTAS = 5

MODBUS_TUF = {
    "0x01": {
        "nombre_registro": "caudal instantáneo",
        "unidad": "m3/h",
        "multiplicador": 0.1,
        "tipo_modbus": "Holding",
    },
    "0x03": {
        "nombre_registro": "velocidad de fluido",
        "unidad": "m/s",
        "multiplicador": 0.01,
        "tipo_modbus": "Input",
    },
    "0x09": {
        "nombre_registro": "totalizador positivo",
        "unidad": "m3",
        "multiplicador": 1.0,
        "tipo_modbus": "Holding",
    },
}


def consultar_registro(direccion):
    """Consulta una dirección sin lanzar error cuando no existe."""
    if not isinstance(direccion, str):
        raise TypeError("La dirección debe ingresarse como texto.")
    clave = direccion.strip().lower()
    return MODBUS_TUF.get(clave)


def main():
    """Ejecuta hasta cinco intentos de consulta en consola."""
    print("SISTEMA DE CONSULTA MODBUS - TUF-2000M")
    print("Registros: 0x01, 0x03 y 0x09. Escriba 'salir' para terminar.")
    for intento in range(1, MAX_CONSULTAS + 1):
        print(f"Intento {intento} de {MAX_CONSULTAS}")
        entrada = input("Dirección hexadecimal: ").strip()
        if entrada.lower() == "salir":
            print("Consulta finalizada por el usuario.")
            break
        if len(entrada) > 5:
            print("Entrada demasiado larga. Intente de nuevo.")
            continue
        registro = consultar_registro(entrada)
        if registro is None:
            print("Registro no encontrado.")
            continue
        for clave, valor in registro.items():
            print(f"{clave}: {valor}")
    else:
        print("Se alcanzó el número máximo de consultas.")


if __name__ == "__main__":
    main()
