"""Pruebas de lectura, guardado y recuperación del archivo JSON."""

import json
import tempfile
import unittest
from pathlib import Path

from almacen import Almacen


class TestAlmacen(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(self.carpeta.cleanup)
        self.ruta = Path(self.carpeta.name) / "progreso.json"

    def test_crea_el_archivo_en_la_primera_ejecucion(self):
        completadas, avisos = Almacen(self.ruta).cargar()

        self.assertEqual(completadas, set())
        self.assertEqual(avisos, [])
        self.assertTrue(self.ruta.exists())

        datos = json.loads(self.ruta.read_text(encoding="utf-8"))
        self.assertIn("_formato", datos)
        self.assertIn("Categoria|Tarea|Subtarea", datos["_formato"])
        self.assertEqual(datos["version"], 2)
        self.assertEqual(datos["completadas"], [])
        self.assertEqual(list(self.ruta.parent.glob("*.tmp")), [])

    def test_guarda_y_carga_entre_instancias(self):
        claves = {
            "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario",
            "Exploración|Cubrir los tres estados del juego base|Visitar al menos 1 ciudad en Nevada",
        }
        ok, error = Almacen(self.ruta).guardar(claves)

        self.assertTrue(ok)
        self.assertIsNone(error)

        # Nueva instancia = simula volver a abrir la aplicación.
        cargadas, avisos = Almacen(self.ruta).cargar()

        self.assertEqual(cargadas, claves)
        self.assertEqual(avisos, [])

    def test_json_dañado_se_respeta_con_copia_y_aviso(self):
        self.ruta.write_text("{esto no es json válido", encoding="utf-8")

        cargadas, avisos = Almacen(self.ruta).cargar()

        self.assertEqual(cargadas, set())
        self.assertEqual(len(avisos), 1)
        self.assertEqual(avisos[0]["tipo"], "error")
        self.assertIn("no se pudo leer", avisos[0]["mensaje"])

        respaldos = list(self.ruta.parent.glob("progreso.json.dañado-*"))
        self.assertEqual(len(respaldos), 1)
        self.assertEqual(
            respaldos[0].read_text(encoding="utf-8"),
            "{esto no es json válido",
        )

        # El archivo nuevo quedó utilizable.
        self.assertEqual(
            json.loads(self.ruta.read_text(encoding="utf-8"))["completadas"],
            [],
        )

    def test_formato_inesperado_se_respeta(self):
        self.ruta.write_text(json.dumps(["no", "es", "un", "objeto"]), encoding="utf-8")

        cargadas, avisos = Almacen(self.ruta).cargar()

        self.assertEqual(cargadas, set())
        self.assertEqual(len(avisos), 1)
        self.assertEqual(len(list(self.ruta.parent.glob("progreso.json.dañado-*"))), 1)

    def test_ignora_claves_que_no_son_texto(self):
        self.ruta.write_text(
            json.dumps({"completadas": ["valida|clave|sub", 123, None, "otra|clave|sub"]}),
            encoding="utf-8",
        )

        cargadas, avisos = Almacen(self.ruta).cargar()

        self.assertEqual(cargadas, {"valida|clave|sub", "otra|clave|sub"})
        self.assertEqual(avisos, [])

    def test_fallo_de_guardado_no_rompe_el_archivo_anterior(self):
        clave_original = "Progresión y Negocio|Comprar tu primer camión propio|Comprar tu primer camión en un concesionario"
        almacen = Almacen(self.ruta)
        almacen.guardar({clave_original})

        import almacen as mod_almacen
        original_replace = mod_almacen.os.replace

        def replace_que_falla(src, dst):
            if str(src).endswith(".tmp") and "progreso.json." in str(Path(src).name):
                raise OSError("fallo simulado al reemplazar")
            return original_replace(src, dst)

        with unittest.mock.patch("almacen.os.replace", new=replace_que_falla):
            ok, error = almacen.guardar({"otra|clave|sub"})

        self.assertFalse(ok)
        self.assertIn("No se pudo guardar", error)
        self.assertEqual(list(self.ruta.parent.glob("*.tmp")), [])
        self.assertEqual(
            set(json.loads(self.ruta.read_text(encoding="utf-8"))["completadas"]),
            {clave_original},
        )


if __name__ == "__main__":
    unittest.main()
