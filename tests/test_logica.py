"""Pruebas de la generación de tareas y de los cálculos de avance."""

import unittest
from unittest import mock

import config
import logica


class TestCombinaciones(unittest.TestCase):
    def test_total_hojas(self):
        self.assertEqual(logica.total_combinaciones(), 36)

    def test_cantidad_y_unicidad(self):
        combinaciones = list(logica.generar_combinaciones())

        self.assertEqual(len(combinaciones), 36)
        self.assertEqual(len(set(combinaciones)), 36)
        self.assertEqual(
            {c[0] for c in combinaciones},
            {categoria["nombre"] for categoria in config.CATEGORIAS},
        )

    def test_categorias_y_tareas_esperadas(self):
        arbol = logica.arbol()
        self.assertEqual(
            [c["categoria"] for c in arbol],
            ["Progresión y Negocio", "Conducción y Habilidad", "Exploración"],
        )
        self.assertEqual([len(c["tareas"]) for c in arbol], [4, 4, 3])
        self.assertEqual(
            [len(t.get("subtareas", [])) for c in arbol for t in c["tareas"]],
            [3, 3, 3, 5, 2, 3, 3, 3, 5, 3, 3],
        )

    def test_clave_legible(self):
        self.assertEqual(
            logica.clave("Exploración", "Activar miradores (Viewpoints) del juego base", "Activar 5 miradores (Viewpoints)"),
            "Exploración|Activar miradores (Viewpoints) del juego base|Activar 5 miradores (Viewpoints)",
        )
        self.assertEqual(
            logica.clave("Categoría", "Tarea sin subtareas"),
            "Categoría|Tarea sin subtareas",
        )

    def test_arbol_cubre_las_mismas_hojas(self):
        vistos = set()
        cantidad = 0

        for categoria in logica.arbol():
            for tarea in categoria["tareas"]:
                subtareas = tarea.get("subtareas") or []
                if subtareas:
                    self.assertIn("clave_grupo", tarea)
                    for subtarea in subtareas:
                        vistos.add(subtarea["clave"])
                        cantidad += 1
                        self.assertIn("detalle", subtarea)
                else:
                    vistos.add(tarea["clave"])
                    cantidad += 1
                    self.assertIn("detalle", tarea)

        self.assertEqual(cantidad, 36)
        self.assertEqual(vistos, logica.claves_validas())

    def test_las_listas_se_pueden_modificar(self):
        categorias = [
            {
                "nombre": "A",
                "tareas": [
                    {
                        "nombre": "T1",
                        "detalle": "",
                        "subtareas": [
                            {"nombre": "S1", "detalle": ""},
                            {"nombre": "S2", "detalle": ""},
                        ],
                    },
                    {"nombre": "T2", "detalle": ""},
                ],
            },
        ]
        with mock.patch.object(config, "CATEGORIAS", categorias):
            self.assertEqual(logica.total_combinaciones(), 3)
            self.assertEqual(len(logica.claves_validas()), 3)
            self.assertEqual(logica.claves_de_tarea("A", categorias[0]["tareas"][0]), ["A|T1|S1", "A|T1|S2"])


class TestPorcentaje(unittest.TestCase):
    def test_porcentaje_numerico(self):
        self.assertEqual(logica.porcentaje(0, 36), 0.0)
        self.assertEqual(logica.porcentaje(1, 36), 2.8)
        self.assertEqual(logica.porcentaje(36, 36), 100.0)

    def test_porcentaje_con_formato_español(self):
        self.assertEqual(logica.formatear_porcentaje(0, 36), "0 %")
        self.assertEqual(logica.formatear_porcentaje(1, 36), "2,8 %")
        self.assertEqual(logica.formatear_porcentaje(35, 36), "97,2 %")
        self.assertEqual(logica.formatear_porcentaje(36, 36), "100 %")
        # Límites anti-confusión
        self.assertEqual(logica.formatear_porcentaje(1, 10000), "< 0,1 %")
        self.assertEqual(logica.formatear_porcentaje(9999, 10000), "> 99,9 %")

    def test_separador_de_miles(self):
        self.assertEqual(logica.formatear_numero(0), "0")
        self.assertEqual(logica.formatear_numero(123), "123")
        self.assertEqual(logica.formatear_numero(6864), "6.864")

    def test_resumen_completo(self):
        self.assertEqual(logica.formatear_resumen(3, 36), "3 de 36 — 8,3 %")
        self.assertEqual(logica.formatear_resumen(36, 36), "36 de 36 — 100 %")


if __name__ == "__main__":
    unittest.main()
