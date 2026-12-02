# ATS-Completionist — Registro de progreso

<img src="assets/icono.png" alt="Icono de la aplicación" width="88" align="right" />

Aplicación de escritorio sencilla para llevar el avance en el juego base de
**American Truck Simulator** (sin DLCs). La meta es completar los objetivos
principales dentro de **California, Nevada y Arizona**.

La aplicación incluye **3 categorías** y **9 tareas** de completado, con
progreso total, progreso por categoría y guardado automático.

## Objetivos incluidos

### Progresión y Negocio
- **Comprar tu primer camión propio:** Dejar de hacer trabajos rápidos y gestionar tu propio vehículo.
- **Mejorar tu garaje inicial al máximo y llenarlo (5 camiones y 5 conductores):** Experimentar la gestión básica de flota y ver ingresos pasivos.
- **Comprar un segundo garaje en otro estado:** Expandir tu empresa fuera de tu ciudad base (dentro de California, Nevada o Arizona).
- **Alcanzar el nivel 20-25 de conductor:** Suficiente para desbloquear todas las piezas de personalización y casi todas las habilidades.

### Conducción y Habilidad
- **Completar un viaje de larga distancia (+1,000 millas / 1,600 km):** Vivir la experiencia real de ruta cruzando los estados del juego base.
- **Entregar una carga frágil, urgente o peligrosa (ADR) sin daños:** Lograr una entrega perfecta con bonificación máxima.
- **Estacionar un remolque articulado en dificultad máxima (90 XP):** Dominar la maniobra más difícil del juego sin usar el aparcamiento automático.

### Exploración
- **Visitar al menos 15-20 ciudades distintas:** Conocer la variedad de paisajes del juego base (California, Nevada y Arizona).
- **Activar 10 miradores (Viewpoints):** Ver las cinemáticas de los lugares más emblemáticos del mapa base.

## Ejecutable para Windows (sin instalar Python)

1. Descarga o copia **`ATS-Completionist.exe`** en una carpeta donde puedas escribir, por ejemplo `C:\Users\Kevin\Tools\ATS-Completionist`.
2. Haz doble clic en **`ATS-Completionist.exe`**. No hace falta tener Python instalado.

El archivo `progreso.json` se crea **junto al .exe** y se carga al volver a abrir la aplicación.

El ejecutable no está firmado digitalmente, así que es posible que Windows SmartScreen muestre un aviso la primera vez. Pulsa **«Más información»** y luego **«Ejecutar de todas formas»**. También necesitas WebView2, que viene incluido en Windows 10 y 11 actualizados; si falta, puedes instalarlo desde [microsoft.com/edge/webview2](https://developer.microsoft.com/microsoft-edge/webview2/).

## Requisitos para ejecutar desde el código

- Python 3.9 o superior.
- [pywebview](https://pywebview.flowrl.com/) (se instala con `pip`).
- Conexión a internet para cargar Bootstrap desde un CDN, que da estilo a la interfaz. Sin internet la app sigue funcionando, pero se verá sin estilos.

### Dependencias del sistema en Linux

pywebview usa WebKitGTK en Linux. En Ubuntu/Debian instala también:

```bash
sudo apt update
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-3.0 gir1.2-webkit2-4.1
```

Si tu distribución es más antigua y no encuentra `gir1.2-webkit2-4.1`, prueba con `gir1.2-webkit2-4.0`.

En Windows, pywebview usa el motor WebView2, que ya viene con Windows 10 y 11. En macOS usa WebKit, incluido en el sistema.

## Instalación y ejecución

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Athirtro/ats-completionist.git
   cd ats-completionist
   ```

2. Crea un entorno virtual (recomendado):

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

3. Instala dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Abre la aplicación:

   ```bash
   python app.py
   ```

En la primera ejecución se crea el archivo `progreso.json` junto a `app.py`. Si ya existe, se carga automáticamente.

## Cómo se usa

- Arriba, fijo en pantalla, verás el avance total, por ejemplo: **«3 de 9 — 33,3 %»**.
- La lista está agrupada por categorías. Pulsa una categoría para desplegarla/contraerla y usa **«Expandir todo»** / **«Contraer todo»** según necesites.
- Marca la casilla cuando completes una tarea. Puedes desmarcarla en cualquier momento.
- Cada cambio se guarda de inmediato; no hay botón de guardar.
- **«Reiniciar todo el progreso»** borra todo, después de pedir confirmación.

Si el archivo `progreso.json` está dañado, la aplicación no se cierra: muestra un aviso, guarda una copia con un nombre como `progreso.json.dañado-20260101-120000` y empieza con el progreso vacío. Si no puede escribir, también lo avisa y ofrece un botón para reintentar el guardado.

## Formato del progreso

El archivo JSON solo guarda las tareas completadas:

```json
{
  "_formato": "Tareas completadas. Clave: Categoria|Tarea. Este archivo lo gestiona la aplicación; no hace falta editarlo a mano.",
  "version": 1,
  "completadas": [
    "Progresión y Negocio|Comprar tu primer camión propio"
  ]
}
```

La clave de cada tarea tiene el formato `Categoria|Tarea`. El archivo se escribe de forma atómica para evitar corrupciones si la app se cierra de golpe.

`progreso.json` es un dato personal y está excluido del repositorio mediante `.gitignore`.

## Cambiar categorías o tareas

Todas las tareas están en **`config.py`**, en un único lugar. Al modificarlas y volver a abrir la aplicación, las tareas se recalculan solas. No hay que tocar el HTML ni el JavaScript.

Los registros guardados que ya no correspondan a ninguna tarea actual se ignoran al calcular el avance y se descartan en el siguiente guardado. La app avisa de cuántos registros obsoletos encontró.

## Compilar el ejecutable de Windows

El repositorio incluye `ATS-Completionist.spec` y el flujo `.github/workflows/build-windows.yml`, que compila y publica el `.exe`.

Para compilarlo en un Windows con Python instalado:

```powershell
py -m pip install -r requirements.txt pyinstaller pillow
pyinstaller --noconfirm ATS-Completionist.spec
```

El resultado queda en `dist\ATS-Completionist.exe`.

## Pruebas

Desde la carpeta del proyecto:

```bash
python -m unittest discover -s tests -v
```

Las pruebas verifican, entre otras cosas:

- Que se generan exactamente **9** tareas en **3** categorías.
- Que el porcentaje y su formato son correctos.
- Que marcar, desmarcar y reiniciar persisten al volver a abrir la app.
- Que un JSON dañado se respalda y la aplicación sigue funcionando.
- Que las claves inexistentes se ignoran en lugar de contar en el avance.

No necesitan pywebview ni abrir una ventana.

## Estructura del proyecto

```
ats-completionist/
├── app.py                 # Abre la ventana de escritorio con pywebview
├── api.py                 # Puente entre la interfaz y el progreso
├── almacen.py             # Lectura/escritura atómica del JSON
├── logica.py              # Tareas, porcentajes y agrupación para la interfaz
├── config.py              # Categorías y tareas (único lugar donde se editan)
├── ui/
│   ├── index.html         # Interfaz con Bootstrap
│   ├── app.js             # Lógica de la vista (JavaScript vanilla)
│   └── estilos.css        # Estilos propios y accesibilidad
├── assets/
│   ├── icono.ico          # Icono del ejecutable y de la ventana
│   └── icono.png          # Icono para documentación
├── tests/
│   ├── test_logica.py
│   ├── test_almacen.py
│   └── test_api.py
├── .github/workflows/
│   └── build-windows.yml  # Compilación automática del .exe
├── ATS-Completionist.spec # Configuración de PyInstaller
└── requirements.txt
```
