# Tarea Final – Algoritmos Genéticos (PyGAD)

### Integrantes del equipo
- **JESUS EDUARDO RAMIREZ HERNANDEZ** — `220365`
- **CRISTIAN ALEXIS MAGAÑA MENDEZ** — `221480`
- **ALEXIS MARTINEZ DORANTES** — `191524`

### Materia
Programación Avanzada

### Profesor
Jesus Alejandro Flores Hernandez

---

## Descripción

Entrega final en equipo para la materia de **Programación Avanzada** (UNACAR – Facultad de Ciencias de la Información), dedicada al estudio teórico y práctico de los **Algoritmos Genéticos** utilizando Python y la biblioteca **PyGAD**, a partir del cuaderno de clase en Google Colab:
https://colab.research.google.com/drive/1vbEApKc15iZs1fvRocaPspyXq0iAOKln?usp=sharing

El objetivo práctico es encontrar el vector de 6 pesos $w = [w_1, w_2, w_3, w_4, w_5, w_6]$ que satisfaga la ecuación lineal:

$$y = w_1(4) + w_2(-2) + w_3(3.5) + w_4(5) + w_5(-11) + w_6(-4.7) = 44$$

---

## Estructura del Proyecto

| Archivo | Descripción |
| :--- | :--- |
| `resumen_algoritmos_geneticos.md` | Resumen teórico completo sobre algoritmos genéticos (población, individuo/cromosoma, gen, alelo, generación, fitness, selección natural, herencia, variación, elitismo, ciclo evolutivo) y análisis del código y resultados. |
| `Algoritmos_Geneticos_Presentacion.pptx` | Presentación de PowerPoint (10 diapositivas) con portada del equipo, introducción, conceptos teóricos, ciclo evolutivo, explicación del problema y del código, gráficas de convergencia y conclusiones. |
| `algoritmo_genetico_pygad.py` | Script en Python con la implementación completa del cuaderno Colab en PyGAD y generación automática de gráficas. |
| `colab_notebook.ipynb` | Cuaderno original de Google Colab descargado para consulta y reproducibilidad. |
| `evolucion_fitness.png` | Gráfica de evolución del fitness generada por `PyGAD`. |
| `convergencia_resultados.png` | Gráfica comparativa de evolución del fitness y convergencia de la salida predicha hacia el objetivo ($y = 44$). |

---

## Requisitos y Ejecución

1. Tener instalado Python 3 y las bibliotecas necesarias:
   ```bash
   pip install pygad numpy matplotlib
   ```
2. Ejecutar el script desde esta carpeta:
   ```bash
   python algoritmo_genetico_pygad.py
   ```

---

## Resultados de Ejecución (`random_seed=42`)

| Métrica | Valor obtenido |
| :--- | :--- |
| **Mejores pesos ($w$)** | `[0.6218, 5.6157, 2.8344, 2.3084, -2.3928, -1.0562]` |
| **Salida predicha ($y$)** | `44.0034` |
| **Objetivo** | `44` |
| **Error absoluto** | `0.003366` (~`0.0077%`) |
| **Fitness final** | `297.017811` |
