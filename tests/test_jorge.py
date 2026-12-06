"""Pruebas del aporte de Jorge Rojas con Python unittest."""

import unittest

from src.autoclave_jorge import simular_autoclave
from src.tuf2000m_jorge import consultar_registro, MODBUS_TUF


class AutoclaveTests(unittest.TestCase):
    def test_quince_muestras_por_defecto(self):
        self.assertEqual(len(simular_autoclave()), 15)

    def test_calentando(self):
        self.assertEqual(simular_autoclave(100, 1)[0][2],
                         "Calentando autoclave")

    def test_fase_estable(self):
        self.assertEqual(simular_autoclave(118, 1)[0][2],
                         "Fase estable de esterilización")

    def test_enfriamiento(self):
        self.assertEqual(simular_autoclave(124, 1)[0][2],
                         "Enfriamiento activo")

    def test_parada(self):
        resultados = simular_autoclave(131)
        self.assertEqual(len(resultados), 1)
        self.assertIn("ALERTA CRÍTICA", resultados[0][2])

    def test_valor_no_finito(self):
        with self.assertRaises(ValueError):
            simular_autoclave(float("nan"))


class ModbusTests(unittest.TestCase):
    def test_registros_tres(self):
        self.assertEqual(set(MODBUS_TUF), {"0x01", "0x03", "0x09"})

    def test_direccion_valida(self):
        self.assertEqual(consultar_registro("0x01")["unidad"], "m3/h")

    def test_mayusculas_y_espacios(self):
        self.assertEqual(consultar_registro(" 0X03 ")["unidad"], "m/s")

    def test_direccion_desconocida(self):
        self.assertIsNone(consultar_registro("0xff"))

    def test_tipo_incorrecto(self):
        with self.assertRaises(TypeError):
            consultar_registro(3)


if __name__ == "__main__":
    unittest.main()
