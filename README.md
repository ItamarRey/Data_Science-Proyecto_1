# Crónica de un Análisis: Desmontando Mitos en la Industria del Videojuego

## Introducción y Objetivo
Este proyecto nace para explorar las entrañas de **Backloggd**, una plataforma donde los jugadores registran lo que juegan y lo que quieren jugar. A diferencia de un simple listado, estos datos nos permiten entender no solo qué juegos son populares, sino cómo se comporta realmente la comunidad. El objetivo ha sido identificar patrones que relacionen el interés de los usuarios con la calidad real de los juegos, y ver cómo ha evolucionado la industria y sus lanzamientos a lo largo del tiempo.

## El Dataset: La Materia Prima
Para este estudio, hemos trabajado con un dataset de más de 1.5K videojuegos lanzados entre 1980 y 2023. Incluye datos clave como el `Rating` (la nota), `Backlogs` (juegos pendientes), `Wishlist` (lista de deseos), géneros y fechas de lanzamiento. Estos números son los que nos dan la pista de qué es lo que de verdad le importa a la comunidad gamer.

## Metodología: El Camino del Dato
La primera fase fue de limpieza pura. El dataset original tenía bastantes "trampas": cifras con "K" (como 9.1K en vez de 9100) y valores nulos que podían estropear el análisis. Para solucionarlo, montamos un pipeline modular con un script `main.py` que organiza todo el proceso:

1. **Carga y Validación:** Usando `io.py` y `utils.py`, nos aseguramos de que no falten columnas y que los ratings estén en el rango correcto (0 a 5) antes de empezar.
2. **Limpieza y Transformación:** Con `cleaning.py`, convertimos los datos a números reales y gestionamos los huecos de información.
3. **Ingeniería de Variables:** En `features.py`, añadimos nuevas formas de ver los datos, como agrupar los juegos por décadas o clasificar a los estudios según el tamaño del equipo.

## Hallazgos y Preguntas de Investigación
El análisis se centra en cuatro preguntas que desafían lo que solemos pensar del sector:

* **¿El "hype" predice la calidad? (Q1):** Analizamos la relación entre los "Backlogs" (el interés acumulado) y la nota final. Hay una correlación positiva clara (r ≈ 0.45), lo que demuestra que los juegos que generan mucha expectativa suelen cumplir con lo que prometen.
* **Cómo ha cambiado el mercado (Q2):** Se ve una evolución total. En los 90 mandaban los RPG y las plataformas, pero en la última década el género **Indie** ha explotado y la **Aventura** se ha convertido en el motor principal.
* **Talento vs. Presupuesto (Q3):** Al comparar el tamaño del equipo con la nota, los datos dicen que el dinero no lo es todo. Los desarrolladores **Indie y Solo** consiguen puntuaciones que no tienen nada que envidiar a las grandes producciones **AAA**.
* **El mito de la Navidad (Q4):** Al mirar las `Wishlists` por mes, los datos nos dieron una sorpresa. El mayor interés no está en diciembre por las campañas navideñas, sino en el primer semestre del año (febrero a mayo), que es cuando el jugador "core" está más activo buscando novedades.

## Conclusión y lo que viene después
En resumen, este análisis nos ha servido para ver que, una vez que limpias el "ruido" de tantas filas de datos, aparecen historias muy claras sobre cómo está cambiando la industria y qué es lo que realmente valoramos los jugadores. 

Además, lo mejor de haber montado todo con esta estructura de carpetas y módulos (`src/`, `main.py`, etc.) es que el proyecto no se queda "muerto" aquí. Si mañana sale un dataset actualizado con los juegos de 2024 o 2025, no tenemos que volver a escribir nada: simplemente cambiamos el archivo de entrada, ejecutamos el script y en un par de segundos tenemos las nuevas gráficas listas. Es un sistema pensado para que el trabajo de limpieza y análisis sea automático y transparente de principio a fin.

---

## 🛠️ Guía Técnica de Ejecución
Para replicar este estudio en vuestro equipo:

1. **Preparación:** Crear un entorno virtual e instalar las librerías necesarias:
   ```bash
   pip install -r requirements.txt
2. **Procesamiento:** Ejecutar el script principal para procesar los datos:
    ```bash
   python main.py
3. **Exploración:** Abrir el archivo `eda.ipynb` para ver las gráficas finales y todo el análisis detallado.