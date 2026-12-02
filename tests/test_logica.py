"""Pruebas de la generación de tareas y de los cálculos de avance."""

import unittest
from unittest import mock

import config
import logica


class TestCombinaciones(unittest.TestCase):
    def test_total_es_9(self):
        self.assertEqual(logica.total_combinaciones(), 9)

    def test_cantidad_y_unicidad(self):
        combinaciones = list(logica.generar_combinaciones())

        self.assertEqual(len(combinaciones), 9)
        self.assertEqual(len(set(combinaciones)), 9)
        self.assertEqual(
            {c[0] for c in combinaciones},
            {categoria["nombre"] for categoria in config.CATEGORIAS},
        )

    def test_categorias_y_tareas_esperadas(self):
        arbol = logica.arbol()
        self.assertEqual([c["categoria"] for c in arbol], [
            "Progresión y Negocio",
            "Conducción y Habilidad",
            "Exploración",
        ])
        self.assertEqual([len(c["tareas"]) for c in arbol], [4, 3, 2])

    def test_clave_legible(self):
        self.assertEqual(
            logica.clave("Exploración", "Activar 10 miradores (Viewpoints)"),
            "Exploración|Activar 10 miradores (Viewpoints)",
        )

    def test_arbol_cubre_las_mismas_tareas(self):
        vistos = set()
        cantidad = 0

        for categoria in logica.arbol():
            for tarea in categoria["tareas"]:
                vistos.add((categoria["categoria"], tarea["tarea"]))
                cantidad += 1
                self.assertIn("detalle", tarea)

        self.assertEqual(cantidad, 9)
        self.assertEqual(vistos, set(logica.generar_combinaciones()))

    def test_las_listas_se_pueden_modificar(self):
        categorias = [
            {"nombre": "A", "tareas": [{"nombre": "T1", "detalle": ""}, {"nombre": "T2", "detalle": ""}]},
            {"nombre": "B", "tareas": [{"nombre": "T3", "detalle": ""}]},
        ]
        with mock.patch.object(config, "CATEGORIAS", categorias):
            self.assertEqual(logica.total_combinaciones(), 3)
            self.assertEqual(len(list(logica.generar_combinaciones())), 3)


class TestPorcentaje(unittest.TestCase):
    def test_porcentaje_numerico(self):
        self.assertEqual(logica.porcentaje(0, 9), 0.0)
        self.assertEqual(logica.porcentaje(1, 9), 11.1)
        self.assertEqual(logica.porcentaje(9, 9), 100.0)

    def test_porcentaje_con_formato_español(self):
        self.assertEqual(logica.formatear_porcentaje(0, 9), "0 %")
        self.assertEqual(logica.formatear_porcentaje(1, 9), "11,1 %")
        self.assertEqual(logica.formatear_porcentaje(8, 9), "88,9 %")
        self.assertEqual(logica.formatear_porcentaje(9, 9), "100 %")
        # Límites anti-confusión
        self.assertEqual(logica.formatear_porcentaje(1, 10000), "< 0,1 %")
        self.assertEqual(logica.formatear_porcentaje(9999, 10000), "> 99,9 %")

    def test_separador_de_miles(self):
        self.assertEqual(logica.formatear_numero(0), "0")
        self.assertEqual(logica.formatear_numero(123), "123")
        self.assertEqual(logica.formatear_numero(6864), "6.864")

    def test_resumen_completo(self):
        self.assertEqual(logica.formatear_resumen(3, 9), "3 de 9 — 33,3 %")
        self.assertEqual(logica.formatear_resumen(9, 9), "9 de 9 — 100 %")


if __name__ == "__main__":
    unittest.main()
