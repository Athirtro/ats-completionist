"""Pruebas del puente que usa la interfaz (sin abrir la ventana)."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import logica
from almacen import Almacen
from api import Api


class TestApi(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(self.carpeta.cleanup)
        self.ruta = Path(self.carpeta.name) / "progreso.json"

    def crear_api(self):
        return Api(self.ruta)

    def test_estado_inicial(self):
        estado = self.crear_api().obtener_estado()

        self.assertEqual(estado["juego"], "American Truck Simulator")
        self.assertEqual(estado["total"], 36)
        self.assertEqual(estado["completadas"], 0)
        self.assertEqual(estado["resumen_texto"], "0 de 36 — 0 %")
        self.assertEqual(estado["claves_completadas"], [])
        self.assertEqual(estado["avisos"], [])
        self.assertTrue(self.ruta.exists())
        self.assertEqual(len(estado["arbol"]), 3)
        self.assertEqual([len(c["tareas"]) for c in estado["arbol"]], [4, 4, 3])
        tarea = estado["arbol"][0]["tareas"][0]
        self.assertIn("subtareas", tarea)
        self.assertEqual(len(tarea["subtareas"]), 3)
        self.assertIn("detalle", tarea["subtareas"][0])

    def test_marcar_y_desmarcar_persiste_entre_ejecuciones(self):
        clave = "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario"

        respuesta = self.crear_api().marcar(clave, True)
        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 1)

        segundo_arranque = self.crear_api().obtener_estado()
        self.assertIn(clave, segundo_arranque["claves_completadas"])
        self.assertEqual(segundo_arranque["completadas"], 1)

        respuesta = self.crear_api().marcar(clave, False)
        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 0)

        tercer_arranque = self.crear_api().obtener_estado()
        self.assertEqual(tercer_arranque["claves_completadas"], [])

    def test_marcar_tarea_padre_marca_todas_las_subtareas(self):
        clave_grupo = "Progresión y Negocio|Comprar tu primer camión propio"
        api = self.crear_api()

        respuesta = api.marcar(clave_grupo, True)
        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 3)

        estado = api.obtener_estado()
        self.assertEqual(len(estado["claves_completadas"]), 3)
        self.assertTrue(all(c.startswith(clave_grupo + "|") for c in estado["claves_completadas"]))

        respuesta = api.marcar(clave_grupo, False)
        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 0)

    def test_porcentaje_con_3_completadas(self):
        claves = [logica.clave(*c) for c in list(logica.generar_combinaciones())[:3]]
        Almacen(self.ruta).guardar(claves)

        estado = self.crear_api().obtener_estado()

        self.assertEqual(estado["completadas"], 3)
        self.assertEqual(estado["porcentaje"], 8.3)
        self.assertEqual(estado["resumen_texto"], "3 de 36 — 8,3 %")

    def test_reiniciar_borra_el_progreso_guardado(self):
        clave = "Exploración|Cubrir los tres estados del juego base|Visitar al menos 1 ciudad en Nevada"
        api = self.crear_api()
        api.marcar(clave, True)

        respuesta = api.reiniciar()

        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 0)

        datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        self.assertEqual(datos["completadas"], [])

        estado = self.crear_api().obtener_estado()
        self.assertEqual(estado["completadas"], 0)

    def test_clave_inexistente_no_se_guarda(self):
        api = self.crear_api()

        respuesta = api.marcar("Categoría falsa|Tarea falsa|Subtarea falsa", True)

        self.assertFalse(respuesta["ok"])
        self.assertIn("ya no existe", respuesta["error"])
        self.assertEqual(api.obtener_estado()["completadas"], 0)

    def test_tipos_invalidos_no_se_guardan(self):
        api = self.crear_api()

        respuesta = api.marcar(
            "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario",
            "sí",
        )

        self.assertFalse(respuesta["ok"])
        self.assertEqual(api.obtener_estado()["completadas"], 0)

    def test_registros_de_tareas_inexistentes_se_ignoran(self):
        valida = "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario"
        obsoleta = "Categoría antigua|Tarea antigua"
        Almacen(self.ruta).guardar([valida, obsoleta])

        api = self.crear_api()
        estado = api.obtener_estado()

        self.assertEqual(estado["completadas"], 1)
        self.assertEqual(estado["claves_completadas"], [valida])
        self.assertTrue(any(aviso["tipo"] == "info" for aviso in estado["avisos"]))

        api.marcar("Exploración|Cubrir los tres estados del juego base|Visitar al menos 1 ciudad en Nevada", True)
        guardadas = set(json.loads(self.ruta.read_text(encoding="utf-8"))["completadas"])
        self.assertEqual(
            guardadas,
            {valida, "Exploración|Cubrir los tres estados del juego base|Visitar al menos 1 ciudad en Nevada"},
        )

    def test_si_falla_el_guardado_el_progreso_no_cambia(self):
        api = self.crear_api()
        clave = "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario"

        with mock.patch.object(api._almacen, "guardar", return_value=(False, "No hay permisos")):
            respuesta = api.marcar(clave, True)

        self.assertFalse(respuesta["ok"])
        self.assertEqual(respuesta["error"], "No hay permisos")
        self.assertEqual(api.obtener_estado()["completadas"], 0)

    def test_reintentar_guardado(self):
        respuesta = self.crear_api().reintentar_guardado()

        self.assertTrue(respuesta["ok"])
        self.assertEqual(respuesta["completadas"], 0)


if __name__ == "__main__":
    unittest.main()
