"""Puente entre la interfaz web y el progreso guardado.

pywebview expone una instancia de ``Api`` a JavaScript. Cada método público
puede llamarse desde la interfaz y devuelve datos simples (diccionarios,
listas, números y textos) que pywebview convierte a JSON automáticamente.
"""

from __future__ import annotations

import threading
from pathlib import Path

import config
import logica
from almacen import Almacen


class Api:
    def __init__(self, ruta_progreso: str | Path) -> None:
        self._almacen = Almacen(ruta_progreso)
        self._candado = threading.Lock()
        self._claves_validas = logica.claves_validas()
        self._claves_por_grupo = self._construir_claves_por_grupo()

        completadas, avisos = self._almacen.cargar()
        ignoradas = len(completadas - self._claves_validas)
        self._completadas = completadas & self._claves_validas
        if ignoradas:
            avisos.append(
                {
                    "tipo": "info",
                    "mensaje": (
                        f"Se ignoraron {logica.formatear_numero(ignoradas)} registro(s) "
                        "de progreso que ya no corresponden a ninguna tarea actual. "
                        "Se descartarán al guardar el próximo cambio."
                    ),
                }
            )
        self._avisos = avisos

    def _construir_claves_por_grupo(self) -> dict[str, list[str]]:
        grupos: dict[str, list[str]] = {}
        for categoria in logica.arbol():
            nombre_categoria = categoria["categoria"]
            for tarea in categoria["tareas"]:
                subtareas = tarea.get("subtareas") or []
                if subtareas:
                    clave_grupo = tarea.get("clave_grupo") or logica.clave(
                        nombre_categoria, tarea["tarea"]
                    )
                    grupos[clave_grupo] = [s["clave"] for s in subtareas]
        return grupos

    # ------------------------------------------------------------------
    # Métodos que usa la interfaz
    # ------------------------------------------------------------------
    def obtener_estado(self) -> dict:
        """Estado inicial completo: tareas, progreso y avisos."""
        with self._candado:
            estado = self._resumen()
            estado.update(
                {
                    "juego": config.NOMBRE_JUEGO,
                    "arbol": logica.arbol(),
                    "claves_completadas": sorted(self._completadas),
                    "avisos": list(self._avisos),
                }
            )
            return estado

    def marcar(self, clave: str, completada: bool) -> dict:
        """Marca o desmarca una subtarea/tarea y guarda el cambio al instante.

        Si la clave corresponde a una tarea con subtareas, aplica el cambio a
        todas sus subtareas (comportamiento de check-all).
        """
        if not isinstance(clave, str) or not isinstance(completada, bool):
            return self._respuesta_error(
                "La aplicación recibió datos no válidos. Inténtalo de nuevo."
            )

        claves_objetivo: list[str]
        if clave in self._claves_por_grupo:
            claves_objetivo = self._claves_por_grupo[clave]
        elif clave in self._claves_validas:
            claves_objetivo = [clave]
        else:
            return self._respuesta_error(
                "Esa tarea ya no existe en la lista actual. "
                "Cierra y vuelve a abrir la aplicación para actualizarla."
            )

        with self._candado:
            antes = set(self._completadas)
            if completada:
                self._completadas.update(claves_objetivo)
            else:
                for clave_objetivo in claves_objetivo:
                    self._completadas.discard(clave_objetivo)

            guardado, error = self._almacen.guardar(self._completadas)
            if not guardado:
                self._completadas = antes
                return self._respuesta_error(error or "No se pudo guardar el progreso.")

            return self._respuesta_ok()

    def reiniciar(self) -> dict:
        """Borra todo el progreso, pidiendo confirmación desde la interfaz."""
        with self._candado:
            antes = set(self._completadas)
            self._completadas.clear()
            guardado, error = self._almacen.guardar(self._completadas)
            if not guardado:
                self._completadas = antes
                return self._respuesta_error(error or "No se pudo borrar el progreso.")

            return self._respuesta_ok()

    def reintentar_guardado(self) -> dict:
        """Vuelve a escribir el progreso actual (por ejemplo, tras un error)."""
        with self._candado:
            guardado, error = self._almacen.guardar(self._completadas)
            if not guardado:
                return self._respuesta_error(error or "No se pudo guardar el progreso.")
            return self._respuesta_ok()

    # ------------------------------------------------------------------
    # Utilidades internas
    # ------------------------------------------------------------------
    def _resumen(self) -> dict:
        total = logica.total_combinaciones()
        completadas = len(self._completadas)
        return {
            "total": total,
            "completadas": completadas,
            "porcentaje": logica.porcentaje(completadas, total),
            "porcentaje_texto": logica.formatear_porcentaje(completadas, total),
            "resumen_texto": logica.formatear_resumen(completadas, total),
        }

    def _respuesta_ok(self) -> dict:
        return {"ok": True, "error": None, **self._resumen()}

    def _respuesta_error(self, mensaje: str) -> dict:
        return {"ok": False, "error": mensaje, **self._resumen()}
