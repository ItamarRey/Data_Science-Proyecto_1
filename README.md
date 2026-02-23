# Crónica de un Análisis: Desmontando Mitos en la Industria del Videojuego

Este proyecto nace con el objetivo de explorar las entrañas de **Backloggd**, una plataforma donde los jugadores registran su actividad y expectativas. A diferencia de un simple listado, estos datos nos permiten entender no solo qué juegos son populares, sino cómo se comporta realmente la comunidad. 

Nuestra meta ha sido identificar patrones que relacionen el interés de los usuarios con la calidad real de los juegos, analizando la evolución de la industria y el impacto de la estacionalidad en el mercado global.

Para este estudio, hemos trabajado con un dataset que recopila información de más de 1.5K videojuegos lanzados entre 1980 y 2023. 
* **Origen de los datos:** El dataset original puede consultarse y descargarse en el siguiente enlace de Kaggle: [Backloggd Games Dataset](https://www.kaggle.com/datasets/arnabchaki/popular-video-games-1980-2023).
* **Dimensiones clave:** Incluye métricas como el `Rating` (valoración), `Backlogs` (juegos pendientes), `Wishlist` (lista de deseos), géneros y fechas de lanzamiento.

El análisis se articula en torno a cuatro preguntas críticas que desafían las creencias comunes del sector:

* **Q1: ¿El "hype" predice la calidad?** Analizamos si los juegos con más usuarios interesados (`Backlogs`) terminan recibiendo mejores notas.
* **Q2: ¿Cómo han evolucionado los géneros?** Estudiamos el cambio de liderazgo entre géneros desde los años 90 hasta la actualidad.
* **Q3: ¿Influye el tamaño del equipo en la nota?** Comparamos si las grandes producciones AAA realmente superan en calidad a los desarrollos Indie o Solo.
* **Q4: ¿Existe una estacionalidad real en el interés?** Investigamos si el deseo de compra (`Wishlist`) se concentra de verdad en la época navideña o sigue otros patrones.

Para garantizar que el análisis sea reproducible y profesional, hemos diseñado un **pipeline modular**. El flujo de datos se gestiona de forma automática mediante un script central (`main.py`) que coordina los siguientes módulos:

1.  **Lectura y escritura (`src/io.py`):** Carga de datos desde la carpeta `data/raw/` y exportación de datos limpios a `data/processed/`.
2.  **Validación (`src/utils.py`):** Control de calidad inicial para asegurar que no falten columnas y que los rangos de las valoraciones sean correctos.
3.  **Limpieza (`src/cleaning.py`):** Transformación de formatos (como la conversión de valores "K" a miles reales) y gestión de valores nulos.
4.  **Ingeniería de Variables (`src/features.py`):** Creación de nuevas métricas, como la segmentación por décadas y la categorización por tamaño de equipo.
5.  **Visualización (`src/viz.py`):** Generación de gráficas estadísticas con interpretaciones integradas.

Tras ejecutar nuestro pipeline, los resultados nos han revelado historias muy claras sobre la industria:

* **Relación Calidad-Interés:** Confirmamos una correlación positiva clara (r ≈ 0.45). Los juegos que generan mucha expectativa suelen cumplir con lo que prometen en términos de calidad.
* **Explosión Indie:** Se observa una metamorfosis total. Mientras que en los 90 mandaban los RPG, hoy el género **Indie** ha explotado, demostrando que el talento creativo no depende exclusivamente de un gran presupuesto; los equipos pequeños igualan en nota a los gigantes **AAA**.
* **El Mito de la Navidad:** Al analizar las listas de deseos, descubrimos que el interés máximo no ocurre en diciembre. Existe una actividad frenética en el primer semestre del año (febrero a mayo), lo que sugiere que el jugador "core" busca novedades constantemente, independientemente de las campañas de marketing navideño.

---

## 6. 🛠️ Guía Técnica de Ejecución

Para replicar este estudio en vuestro equipo, seguid estos pasos de forma consecutiva:

1. **Preparación del Entorno:**
   ```bash
   # Crear entorno virtual
   python -m venv .venv
   
   # Activar entorno (Windows)
   .venv\Scripts\activate
   # Activar entorno (Mac/Linux)
   source .venv/bin/activate
   
   # Instalar dependencias necesarias
   pip install -r requirements.txt
   ```

2. **Ejecución del Pipeline:**
Es obligatorio procesar primero los datos originales para generar el archivo limpio que utiliza el análisis:
```bash
python main.py

```


Este paso leerá los datos de `data/raw/`, aplicará la lógica de `src/` y guardará el resultado en `data/processed/`.\n

3. **Análisis y Visualización:**
Una vez generado el dataset procesado, podéis abrir el Notebook para explorar las gráficas e interpretaciones:
```bash
jupyter notebook eda.ipynb

```


