"""
Pruebas unitarias para las funciones de main.py.
Ejecución: python3 -m unittest -v test_main
"""

import unittest

from main import remove_duplicates_from_list, sort_list


class TestSortList(unittest.TestCase):
    def test_orden_ascendente(self):
        self.assertEqual(sort_list(["c", "a", "b"]), ["a", "b", "c"])

    def test_orden_descendente(self):
        self.assertEqual(sort_list(["c", "a", "b"], ascending=False), ["c", "b", "a"])

    def test_tipo_no_valido(self):
        with self.assertRaises(RuntimeError):
            sort_list("no es una lista")


class TestRemoveDuplicates(unittest.TestCase):
    def test_elimina_duplicados(self):
        resultado = remove_duplicates_from_list(["a", "b", "a", "c", "b"])
        self.assertEqual(sorted(resultado), ["a", "b", "c"])

    def test_lista_vacia(self):
        self.assertEqual(remove_duplicates_from_list([]), [])


if __name__ == "__main__":
    unittest.main()
