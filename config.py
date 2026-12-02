"""Datos del juego.

Este es el ÚNICO lugar donde se definen las categorías y tareas.
Si agregas o quitas elementos aquí, la aplicación recalcula el progreso
al volver a abrirla.
"""

NOMBRE_JUEGO = "American Truck Simulator"

# Cada tarea tiene un nombre corto (se muestra como título) y un detalle
# (se muestra como descripción). La clave guardada usa Categoria|Tarea.
CATEGORIAS = [
    {
        "nombre": "Progresión y Negocio",
        "tareas": [
            {
                "nombre": "Comprar tu primer camión propio",
                "detalle": "Dejar de hacer trabajos rápidos y gestionar tu propio vehículo.",
            },
            {
                "nombre": "Mejorar tu garaje inicial al máximo y llenarlo (5 camiones y 5 conductores)",
                "detalle": "Experimentar la gestión básica de flota y ver ingresos pasivos.",
            },
            {
                "nombre": "Comprar un segundo garaje en otro estado",
                "detalle": "Expandir tu empresa fuera de tu ciudad base (dentro de California, Nevada o Arizona).",
            },
            {
                "nombre": "Alcanzar el nivel 20-25 de conductor",
                "detalle": "Suficiente para desbloquear todas las piezas de personalización y casi todas las habilidades.",
            },
        ],
    },
    {
        "nombre": "Conducción y Habilidad",
        "tareas": [
            {
                "nombre": "Completar un viaje de larga distancia (+1,000 millas / 1,600 km)",
                "detalle": "Vivir la experiencia real de ruta cruzando los estados del juego base.",
            },
            {
                "nombre": "Entregar una carga frágil, urgente o peligrosa (ADR) sin daños",
                "detalle": "Lograr una entrega perfecta con bonificación máxima.",
            },
            {
                "nombre": "Estacionar un remolque articulado en dificultad máxima (90 XP)",
                "detalle": "Dominar la maniobra más difícil del juego sin usar el aparcamiento automático.",
            },
        ],
    },
    {
        "nombre": "Exploración",
        "tareas": [
            {
                "nombre": "Visitar al menos 15-20 ciudades distintas",
                "detalle": "Conocer la variedad de paisajes del juego base (California, Nevada y Arizona).",
            },
            {
                "nombre": "Activar 10 miradores (Viewpoints)",
                "detalle": "Ver las cinemáticas de los lugares más emblemáticos del mapa base.",
            },
        ],
    },
]
