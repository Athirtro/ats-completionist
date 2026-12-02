"""Generación de tareas y cálculos de avance.

No contiene datos del juego: todo se toma de ``config.py``.
"""

from __future__ import annotations

from typing import Iterator

import config

SEPARADOR = "|"


def clave(categoria: str, tarea: str, subtarea: str | None = None) -> str:
    """Identificador legible y estable de un ítem marcable.

    Las subtareas usan ``Categoria|Tarea|Subtarea``. Las tareas sin subtareas
    (hojas directas) usan ``Categoria|Tarea``.
    """
    partes = [categoria, tarea]
    if subtarea is not None:
        partes.append(subtarea)
    return SEPARADOR.join(partes)


def _subtareas_de(tarea: dict) -> list[dict]:
    subtareas = tarea.get("subtareas")
    if isinstance(subtareas, list) and subtareas:
        return subtareas
    return []


def es_tarea_con_subtareas(tarea: dict) -> bool:
    return bool(_subtareas_de(tarea))


def generar_hojas() -> Iterator[tuple[str, str, str | None]]:
    """Recorre todos los ítems marcables (hojas).

    Devuelve (categoria, tarea, subtarea). ``subtarea`` es None cuando la tarea
    es una hoja directa sin subtareas.
    """
    for categoria in config.CATEGORIAS:
        for tarea in categoria["tareas"]:
            subtareas = _subtareas_de(tarea)
            if subtareas:
                for subtarea in subtareas:
                    yield categoria["nombre"], tarea["nombre"], subtarea["nombre"]
            else:
                yield categoria["nombre"], tarea["nombre"], None


def generar_combinaciones() -> Iterator[tuple[str, str, str | None]]:
    """Alias compatible: recorre hojas marcables."""
    yield from generar_hojas()


def claves_de_tarea(categoria: str, tarea: dict) -> list[str]:
    """Claves de todas las hojas marcables dentro de una tarea."""
    nombre_tarea = tarea["nombre"]
    subtareas = _subtareas_de(tarea)
    if subtareas:
        return [clave(categoria, nombre_tarea, s["nombre"]) for s in subtareas]
    return [clave(categoria, nombre_tarea)]


def claves_de_categoria(categoria: dict) -> list[str]:
    claves: list[str] = []
    for tarea in categoria["tareas"]:
        claves.extend(claves_de_tarea(categoria["nombre"], tarea))
    return claves


def total_combinaciones() -> int:
    """Total de ítems marcables (hojas)."""
    return sum(1 for _ in generar_hojas())


def claves_validas() -> set[str]:
    return {clave(*combinacion) for combinacion in generar_hojas()}


def arbol() -> list[dict]:
    """Agrupa tareas por categoría para la interfaz.

    Cada tarea puede incluir ``subtareas``. Las hojas marcables siempre exponen
    ``clave``.
    """
    resultado = []
    for categoria in config.CATEGORIAS:
        tareas = []
        for tarea in categoria["tareas"]:
            subtareas = _subtareas_de(tarea)
            if subtareas:
                tareas.append(
                    {
                        "tarea": tarea["nombre"],
                        "detalle": tarea.get("detalle", ""),
                        "clave_grupo": clave(categoria["nombre"], tarea["nombre"]),
                        "subtareas": [
                            {
                                "subtarea": subtarea["nombre"],
                                "detalle": subtarea.get("detalle", ""),
                                "clave": clave(
                                    categoria["nombre"],
                                    tarea["nombre"],
                                    subtarea["nombre"],
                                ),
                            }
                            for subtarea in subtareas
                        ],
                    }
                )
            else:
                tareas.append(
                    {
                        "tarea": tarea["nombre"],
                        "detalle": tarea.get("detalle", ""),
                        "clave": clave(categoria["nombre"], tarea["nombre"]),
                        "subtareas": [],
                    }
                )
        resultado.append({"categoria": categoria["nombre"], "tareas": tareas})
    return resultado


def porcentaje(completadas: int, total: int) -> float:
    """Porcentaje redondeado a un decimal (0.0 a 100.0)."""
    if total <= 0:
        return 0.0
    return round(completadas * 100 / total, 1)


def formatear_numero(valor: int) -> str:
    """Formato español con punto de miles: 6864 → «6.864»."""
    return f"{valor:,}".replace(",", ".")


def formatear_porcentaje(completadas: int, total: int) -> str:
    """Formato español con coma decimal: «1,8 %», «50 %», «100 %».

    Con pocos elementos, un solo avance puede redondear a 0,0 % y uno solo
    pendiente a 100,0 %. Para no dar una impresión falsa, se usan los
    límites «< 0,1 %» y «> 99,9 %».
    """
    valor = porcentaje(completadas, total)
    if 0 < completadas < total:
        if valor == 0.0:
            return "< 0,1 %"
        if valor >= 100.0:
            return "> 99,9 %"

    texto = f"{valor:.1f}"
    if texto.endswith(".0"):
        texto = texto[:-2]
    return texto.replace(".", ",") + " %"


def formatear_resumen(completadas: int, total: int) -> str:
    return (
        f"{formatear_numero(completadas)} de {formatear_numero(total)}"
        f" — {formatear_porcentaje(completadas, total)}"
    )
