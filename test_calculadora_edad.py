import unittest

from calculadora_edad import (
    calcular_edad_humana,
    edad_a_anios_totales,
    obtener_etapa_vida,
)


class TestCalculadoraEdad(unittest.TestCase):
    def test_conversion_anios_meses(self):
        self.assertAlmostEqual(edad_a_anios_totales(2, 6), 2.5)
        with self.assertRaises(ValueError):
            edad_a_anios_totales(-1, 0)
        with self.assertRaises(ValueError):
            edad_a_anios_totales(1, 12)

    def test_calculos_basicos(self):
        self.assertEqual(calcular_edad_humana("gato", 1, 0), 15.0)
        self.assertEqual(calcular_edad_humana("perro", 3, 0, "mediano"), 29.0)
        self.assertEqual(obtener_etapa_vida(15.0), "Joven / en crecimiento")


if __name__ == "__main__":
    unittest.main()