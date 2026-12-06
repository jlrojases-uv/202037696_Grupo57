"""Simulación académica del control de temperatura de un autoclave.

Adaptación modular del script aportado por Jorge Leonardo Rojas Estrada.
Los límites son parte del ejercicio; no son especificaciones de seguridad.
"""

from math import isfinite

MAX_MUESTRAS = 15


def simular_autoclave(temperatura_inicial=100.0, max_muestras=MAX_MUESTRAS):
    """Devuelve registros (muestra, temperatura, estado) de la simulación."""
    if not isinstance(temperatura_inicial, (int, float)) or isinstance(
        temperatura_inicial, bool
    ) or not isfinite(temperatura_inicial):
        raise ValueError("La temperatura inicial debe ser numérica y finita.")
    if not isinstance(max_muestras, int) or not 1 <= max_muestras <= 15:
        raise ValueError("El número de muestras debe estar entre 1 y 15.")

    temperatura = float(temperatura_inicial)
    resultados = []
    for muestra in range(1, max_muestras + 1):
        if temperatura > 130:
            estado = "ALERTA CRÍTICA: Parada de emergencia"
            resultados.append((muestra, temperatura, estado))
            break
        if temperatura < 115:
            estado = "Calentando autoclave"
            nueva_temperatura = temperatura + 2
        elif temperatura <= 121:
            estado = "Fase estable de esterilización"
            nueva_temperatura = temperatura + 1
        else:
            estado = "Enfriamiento activo"
            nueva_temperatura = temperatura - 3
        resultados.append((muestra, temperatura, estado))
        temperatura = nueva_temperatura
    return resultados


def main():
    """Muestra por consola una ejecución del ejercicio."""
    registros = simular_autoclave()
    for muestra, _, estado in registros:
        print(f"[Muestra {muestra}] Estado: {estado}")
    if len(registros) == MAX_MUESTRAS and not registros[-1][2].startswith(
        "ALERTA CRÍTICA"
    ):
        print("Finalización controlada: máximo de muestras alcanzado.")


if __name__ == "__main__":
    main()
