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


class DataIntegrityTests(unittest.TestCase):
    def test_empty_statistics(self):
        self.assertEqual(p.estadisticas([]), "No hay países para calcular estadísticas.")

    def test_invalid_country_fields(self):
        for args in [("", "1", "1", "Asia"), ("Test", "1", "1", ""),
                     ("Test", "abc", "1", "Asia"), ("Test", "1", "0", "Asia")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                p.crear_pais(*args)

    def test_csv_rejects_headers_missing_columns_and_duplicates(self):
        samples = ["name,population\nTest,1\n",
                   "nombre,poblacion,superficie,continente\nTest,1,2\n",
                   "nombre,poblacion,superficie,continente\nPerú,1,2,América\nPERU,3,4,America\n"]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.csv"
            for contents in samples:
                path.write_text(contents, encoding="utf-8")
                with self.subTest(contents=contents), self.assertRaises(ValueError):
                    p.cargar_paises(path)

    def test_bom_and_missing_csv(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            self.assertEqual(p.cargar_paises(path), [])
            path.write_text("nombre,poblacion,superficie,continente\nPerú,1,2,América\n", encoding="utf-8-sig")
            self.assertEqual(p.cargar_paises(path)[0]["nombre"], "Perú")

    def test_external_edit_is_preserved_without_mutating_memory(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            rows = []
            p.agregar_pais(rows, path, "Perú", "1", "2", "América")
            snapshot = [row.copy() for row in rows]
            external = path.read_text().replace("Perú,1,2", "Perú,5,2")
            path.write_text(external, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "CSV cambió"):
                p.actualizar_pais(rows, path, "Perú", "8", "2")
            self.assertEqual(rows, snapshot)
            self.assertEqual(path.read_text(), external)
            self.assertEqual(list(Path(folder).iterdir()), [path])

    def test_failed_write_leaves_csv_and_memory_unchanged(self):
        from unittest.mock import patch
        with TemporaryDirectory() as folder:
            path = Path(folder) / "data.csv"
            rows = []
            p.agregar_pais(rows, path, "Perú", "1", "2", "América")
            original = path.read_bytes()
            with patch("paises.os.replace", side_effect=OSError("write failed")):
                with self.assertRaises(OSError):
                    p.agregar_pais(rows, path, "Japón", "3", "4", "Asia")
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(len(rows), 1)
            self.assertEqual(list(Path(folder).iterdir()), [path])

    def test_filter_includes_boundaries_and_sort_does_not_mutate(self):
        rows = [p.crear_pais("Japón", "3", "4", "Asia"), p.crear_pais("Perú", "1", "2", "América")]
        self.assertEqual(p.filtrar_paises(rows, "AMERICA", "1", "1", "2", "2"), [rows[1]])
        ordered = p.ordenar_paises(rows, "poblacion")
        self.assertEqual(ordered[0]["nombre"], "Perú")
        self.assertEqual(rows[0]["nombre"], "Japón")
        with self.assertRaises(ValueError):
            p.ordenar_paises(rows, "invalid")

    def test_cli_works_outside_repo_and_does_not_modify_fixture(self):
        import subprocess
        import sys
        with TemporaryDirectory() as folder:
            path = Path(folder) / "countries.csv"
            contents = "nombre,poblacion,superficie,continente\nPerú,1,2,América\n"
            path.write_text(contents, encoding="utf-8")
            result = subprocess.run([sys.executable, str(Path(p.__file__).resolve()), "--csv", str(path)],
                                    input="4\nperu\n7\n0\n", text=True, capture_output=True,
                                    cwd=folder, timeout=10, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Países encontrados: 1", result.stdout)
            self.assertIn("Mayor población: Perú", result.stdout)
            self.assertEqual(path.read_text(), contents)

if __name__ == "__main__":
    unittest.main()
