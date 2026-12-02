"""Datos del juego.

Este es el ÚNICO lugar donde se definen las categorías y tareas.
Si agregas o quitas elementos aquí, la aplicación recalcula el progreso
al volver a abrirla.
"""

NOMBRE_JUEGO = "American Truck Simulator"

# Estructura: categoría -> tareas -> subtareas.
# Las subtareas son los ítems marcables (hojas). El progreso global cuenta hojas.
# Clave guardada: "Categoria|Tarea|Subtarea".
CATEGORIAS = [
    {
        "nombre": "Progresión y Negocio",
        "tareas": [
            {
                "nombre": "Comprar tu primer camión propio",
                "detalle": "Dejar de hacer trabajos rápidos y gestionar tu propio vehículo.",
                "subtareas": [
                    {
                        "nombre": "Completar trabajos rápidos hasta poder comprar un camión",
                        "detalle": "Ahorra lo necesario para dar el salto a conductor propietario.",
                    },
                    {
                        "nombre": "Comprar tu primer camión en un concesionario",
                        "detalle": "Adquiere un camión propio desde el concesionario.",
                    },
                    {
                        "nombre": "Realizar tu primer trabajo con camión propio",
                        "detalle": "Completa una entrega usando tu propio camión, no un trabajo rápido.",
                    },
                ],
            },
            {
                "nombre": "Mejorar tu garaje inicial y formar una flota",
                "detalle": "Experimentar la gestión básica de flota y ver ingresos pasivos.",
                "subtareas": [
                    {
                        "nombre": "Mejorar el garaje inicial a su capacidad máxima",
                        "detalle": "Amplía el garaje de inicio para disponer de los 5 espacios.",
                    },
                    {
                        "nombre": "Tener 5 camiones en el garaje inicial",
                        "detalle": "Llena todos los espacios del garaje con camiones propios.",
                    },
                    {
                        "nombre": "Contratar 5 conductores en el garaje inicial",
                        "detalle": "Asigna un conductor a cada camión del garaje inicial.",
                    },
                ],
            },
            {
                "nombre": "Expandir tu empresa a otro estado",
                "detalle": "Comprar un segundo garaje y empezar a operar fuera de tu estado inicial (CA, NV o AZ).",
                "subtareas": [
                    {
                        "nombre": "Comprar un segundo garaje en otro estado",
                        "detalle": "El garaje debe estar en California, Nevada o Arizona, en un estado distinto al inicial.",
                    },
                    {
                        "nombre": "Tener al menos 1 camión en el segundo garaje",
                        "detalle": "Traslada o compra un camión para el nuevo garaje.",
                    },
                    {
                        "nombre": "Tener al menos 1 conductor trabajando en el segundo garaje",
                        "detalle": "Asigna un conductor para que genere ingresos desde el nuevo garaje.",
                    },
                ],
            },
            {
                "nombre": "Alcanzar el nivel 25 de conductor",
                "detalle": "Nivel suficiente para desbloquear la mayoría de habilidades y piezas de personalización del juego base.",
                "subtareas": [
                    {
                        "nombre": "Alcanzar el nivel 5",
                        "detalle": "Primeros niveles de experiencia como conductor.",
                    },
                    {
                        "nombre": "Alcanzar el nivel 10",
                        "detalle": "Progresa desbloqueando habilidades y opciones.",
                    },
                    {
                        "nombre": "Alcanzar el nivel 15",
                        "detalle": "Mitad del camino hacia el objetivo.",
                    },
                    {
                        "nombre": "Alcanzar el nivel 20",
                        "detalle": "Ya tienes acceso a la mayoría de habilidades avanzadas.",
                    },
                    {
                        "nombre": "Alcanzar el nivel 25",
                        "detalle": "Objetivo final de progresión del conductor.",
                    },
                ],
            },
        ],
    },
    {
        "nombre": "Conducción y Habilidad",
        "tareas": [
            {
                "nombre": "Completar viajes de larga distancia",
                "detalle": "Vivir la experiencia real de ruta cruzando los estados del juego base.",
                "subtareas": [
                    {
                        "nombre": "Completar un viaje de al menos 1,000 mi / 1,600 km",
                        "detalle": "Acepta y completa un trabajo cuya distancia sea de 1,000 millas (1,600 km) o más.",
                    },
                    {
                        "nombre": "Completar un viaje largo que cruce a otro estado",
                        "detalle": "Realiza un viaje largo que salga de un estado y llegue a otro (CA, NV o AZ).",
                    },
                ],
            },
            {
                "nombre": "Entregar cargas especiales sin daños",
                "detalle": "Lograr entregas perfectas con bonificaciones de carga especial.",
                "subtareas": [
                    {
                        "nombre": "Entregar una carga frágil sin daños",
                        "detalle": "Completa una entrega marcada como frágil con 0% de daño.",
                    },
                    {
                        "nombre": "Entregar una carga de alto valor sin daños",
                        "detalle": "Completa una entrega de alto valor con 0% de daño.",
                    },
                    {
                        "nombre": "Entregar una carga Just-in-Time (importante o urgente) sin daños",
                        "detalle": "Completa una entrega urgente/importante a tiempo y con 0% de daño.",
                    },
                ],
            },
            {
                "nombre": "Dominar las cargas peligrosas (ADR)",
                "detalle": "Transportar mercancías peligrosas con seguridad en el juego base.",
                "subtareas": [
                    {
                        "nombre": "Desbloquear la habilidad ADR",
                        "detalle": "Invierte al menos un punto en la habilidad ADR.",
                    },
                    {
                        "nombre": "Entregar una carga ADR sin daños",
                        "detalle": "Completa cualquier entrega ADR con 0% de daño.",
                    },
                    {
                        "nombre": "Entregar cargas ADR de 3 clases distintas sin daños",
                        "detalle": "Completa entregas sin daño de al menos 3 clases ADR diferentes (de las 6 disponibles).",
                    },
                ],
            },
            {
                "nombre": "Dominar el estacionamiento difícil",
                "detalle": "Dominar la maniobra más exigente sin usar el aparcamiento automático.",
                "subtareas": [
                    {
                        "nombre": "Activar la dificultad de estacionamiento difícil",
                        "detalle": "Configura el estacionamiento en la opción que exige maniobra difícil (máxima recompensa).",
                    },
                    {
                        "nombre": "Completar un estacionamiento difícil con remolque",
                        "detalle": "Realiza la maniobra final en dificultad difícil sin aparcamiento automático.",
                    },
                    {
                        "nombre": "Completar 3 estacionamientos difíciles en ciudades distintas",
                        "detalle": "Repite la maniobra difícil en al menos 3 ciudades diferentes.",
                    },
                ],
            },
        ],
    },
    {
        "nombre": "Exploración",
        "tareas": [
            {
                "nombre": "Descubrir ciudades del juego base",
                "detalle": "Conocer la variedad de paisajes del juego base (California, Nevada y Arizona).",
                "subtareas": [
                    {
                        "nombre": "Descubrir 10 ciudades",
                        "detalle": "Visita y descubre al menos 10 ciudades en el mapa base.",
                    },
                    {
                        "nombre": "Descubrir 20 ciudades",
                        "detalle": "Visita y descubre al menos 20 ciudades en el mapa base.",
                    },
                    {
                        "nombre": "Descubrir 30 ciudades",
                        "detalle": "Visita y descubre al menos 30 ciudades en el mapa base.",
                    },
                    {
                        "nombre": "Descubrir 40 ciudades",
                        "detalle": "Visita y descubre al menos 40 ciudades en el mapa base.",
                    },
                    {
                        "nombre": "Descubrir las 48 ciudades del juego base (CA, NV y AZ)",
                        "detalle": "Descubre todas las ciudades accesibles del mapa base: 22 en California, 10 en Nevada y 16 en Arizona (total 48, según la lista de ciudades de ATS).",
                    },
                ],
            },
            {
                "nombre": "Cubrir los tres estados del juego base",
                "detalle": "Asegúrate de haber rodado por California, Nevada y Arizona.",
                "subtareas": [
                    {
                        "nombre": "Visitar al menos 1 ciudad en California",
                        "detalle": "Descubre cualquier ciudad de California.",
                    },
                    {
                        "nombre": "Visitar al menos 1 ciudad en Nevada",
                        "detalle": "Descubre cualquier ciudad de Nevada.",
                    },
                    {
                        "nombre": "Visitar al menos 1 ciudad en Arizona",
                        "detalle": "Descubre cualquier ciudad de Arizona.",
                    },
                ],
            },
            {
                "nombre": "Activar miradores (Viewpoints) del juego base",
                "detalle": "Ver las cinemáticas de los lugares emblemáticos del mapa base. En CA/NV/AZ hay 14 viewpoints documentados: 11 en California y 3 en Arizona; Nevada no tiene viewpoints propios del juego base.",
                "subtareas": [
                    {
                        "nombre": "Activar 5 miradores (Viewpoints)",
                        "detalle": "Encuentra y activa 5 viewpoints en el mapa base.",
                    },
                    {
                        "nombre": "Activar 10 miradores (Viewpoints)",
                        "detalle": "Encuentra y activa 10 viewpoints en el mapa base.",
                    },
                    {
                        "nombre": "Activar los 14 miradores (Viewpoints) de CA/NV/AZ",
                        "detalle": "Activa todos los viewpoints documentados del juego base: 11 en California y 3 en Arizona.",
                    },
                ],
            },
        ],
    },
]
