"""Generación de tareas y cálculos de avance.

No contiene datos del juego: todo se toma de ``config.py``.
"""

from __future__ import annotations

from typing import Iterator

import config

SEPARADOR = "|"


def clave(categoria: str, tarea: str) -> str:
    """Identificador legible y estable de una tarea."""
    return SEPARADOR.join((categoria, tarea))


def generar_combinaciones() -> Iterator[tuple[str, str]]:
    """Recorre todas las tareas definidas en la configuración."""
    for categoria in config.CATEGORIAS:
        for tarea in categoria["tareas"]:
            yield categoria["nombre"], tarea["nombre"]


def total_combinaciones() -> int:
    return sum(len(categoria["tareas"]) for categoria in config.CATEGORIAS)


def claves_validas() -> set[str]:
    return {clave(*combinacion) for combinacion in generar_combinaciones()}


def arbol() -> list[dict]:
    """Agrupa las tareas por categoría para la interfaz.

    La estructura tiene dos niveles (categoría → tareas). El JavaScript
    solo recorre este árbol.
    """
    return [
        {
            "categoria": categoria["nombre"],
            "tareas": [
                {
                    "tarea": tarea["nombre"],
                    "detalle": tarea.get("detalle", ""),
                }
                for tarea in categoria["tareas"]
            ],
        }
        for categoria in config.CATEGORIAS
    ]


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
