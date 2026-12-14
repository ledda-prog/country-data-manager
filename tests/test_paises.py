import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import paises as p

class CountryTests(unittest.TestCase):
    def setUp(self):
        self.rows = [p.crear_pais("Argentina", "45", "100", "América"),
                     p.crear_pais("Perú", "30", "50", "América"),
                     p.crear_pais("Japón", "120", "80", "Asia")]

    def test_search(self):
        self.assertEqual(p.buscar_paises(self.rows, "PERU"), [self.rows[1]])

    def test_filter(self):
        self.assertEqual(p.filtrar_paises(self.rows, "america", "40", "", "", ""), [self.rows[0]])

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            p.filtrar_paises(self.rows, "", "50", "10", "", "")

    def test_sort(self):
        self.assertEqual(p.ordenar_paises(self.rows, "poblacion", True)[0], self.rows[2])

    def test_validation(self):
        with self.assertRaises(ValueError):
            p.crear_pais("Test", "-1", "0", "Asia")

    def test_statistics(self):
        self.assertIn("Mayor población: Japón", p.estadisticas(self.rows))

    def test_persistence(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "countries.csv"
            rows = []
            p.agregar_pais(rows, path, "Perú", "30", "50", "América")
            self.assertEqual(p.cargar_paises(path), rows)
            with self.assertRaises(ValueError):
                p.agregar_pais(rows, path, "PERU", "30", "50", "América")
            p.actualizar_pais(rows, path, "Perú", "31", "51")
            self.assertEqual(p.cargar_paises(path), rows)
            self.assertEqual(rows[0]["poblacion"], 31)

if __name__ == "__main__":
    unittest.main()
