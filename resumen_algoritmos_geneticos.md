# Tarea Final – Algoritmos Genéticos: Resumen Teórico y Análisis Práctico

**Universidad:** Universidad Autónoma del Carmen (UNACAR) – Facultad de Ciencias de la Información  
**Materia:** Programación Avanzada  
**Profesor:** Jesus Alejandro Flores Hernandez  
**Integrantes del equipo:**
- JESUS EDUARDO RAMIREZ HERNANDEZ (`220365`)
- CRISTIAN ALEXIS MAGAÑA MENDEZ (`221480`)
- ALEXIS MARTINEZ DORANTES (`191524`)

---

## 1. Introducción

Los **Algoritmos Genéticos (AG)** son una familia de metaheurísticas de búsqueda y optimización inspiradas en la teoría de la evolución biológica de Charles Darwin y en los principios de la genética mendeliana. Fueron formalizados por John Holland en la década de 1970.

Su idea central es sencilla pero poderosa: en lugar de resolver un problema analíticamente desde una única estimación inicial, un algoritmo genético mantiene un conjunto de soluciones candidatas que **evolucionan** a lo largo de múltiples iteraciones. Las soluciones más aptas tienen mayor probabilidad de combinarse y transmitir sus características a la siguiente generación, mientras que pequeñas alteraciones aleatorias mantienen la diversidad y evitan que la búsqueda quede atrapada en óptimos locales.

Son especialmente útiles en problemas donde:
- El espacio de búsqueda es grande, no lineal o multidimensional.
- No se dispone de derivadas o la función objetivo es discontinua o ruidosa.
- Se busca una buena solución aproximada en un tiempo razonable.

---

## 2. Conceptos Teóricos Fundamentales

### Conceptos base (analogía biológica → computacional)

| Concepto | Definición teórica | Equivalencia en el ejemplo de PyGAD |
| :--- | :--- | :--- |
| **Población** | Conjunto de soluciones candidatas que coexisten simultáneamente en una misma generación. Su tamaño controla el equilibrio entre exploración y costo computacional. | 10 individuos por generación (`sol_per_pop=10`). |
| **Individuo / Cromosoma** | Una solución candidata completa al problema planteado, codificada como una estructura (vector de números reales, cadena binaria, permutación, etc.). | Un vector de 6 pesos reales: $w = [w_1, w_2, w_3, w_4, w_5, w_6]$. |
| **Gen** | Cada variable de decisión o posición individual dentro del cromosoma. | Cada peso $w_i$ (`num_genes=6`). |
| **Alelo** | El valor concreto que toma un gen específico en un individuo dado. | Un número real asignado a un peso, por ejemplo $w_1 = 2.3$. |
| **Generación** | Una iteración completa del ciclo evolutivo (evaluación → selección → cruce → mutación → reemplazo). | 100 iteraciones completas (`num_generations=100`). |
| **Fitness / Aptitud** | Medida numérica que cuantifica qué tan buena es una solución candidata respecto al objetivo del problema. Guía la presión selectiva. | $f(w) = \frac{1}{|y - 44| + 10^{-6}}$, donde $y = \sum w_i x_i$. |
| **Selección natural** | Mecanismo por el cual los individuos con mayor fitness tienen mayor probabilidad de ser elegidos como padres para reproducirse. | Selección de estado estable (`parent_selection_type="sss"`), eligiendo los 4 mejores (`num_parents_mating=4`). |
| **Herencia** | Proceso mediante el cual los descendientes (hijos) reciben segmentos o características genéticas de sus progenitores (padres). | Combinación de genes de los padres seleccionados mediante cruce. |
| **Variación** | Conjunto de operadores genéticos (cruce y mutación) que generan nuevas combinaciones e introducen diversidad en la población. | Cruce de un punto (`crossover_type="single_point"`) y mutación aleatoria (`mutation_type="random"`, `15%`). |

---

### Conceptos complementarios del ciclo evolutivo

1. **Codificación (Representación):**
   Define cómo se traduce una solución del problema al cromosoma. Los tipos más comunes son:
   - *Binaria:* cadenas de 0s y 1s (clásica en problemas combinatorios).
   - *Real (punto flotante):* vectores de números reales (ideal para optimización continua, como el ajuste de pesos en PyGAD).
   - *Permutación:* secuencias ordenadas sin repetición (por ejemplo, problema del agente viajero).

2. **Inicialización de la población:**
   Se genera la población inicial ($t = 0$), generalmente de forma aleatoria dentro de un dominio acotado (`init_range_low=-2`, `init_range_high=5`). Una buena dispersión inicial ayuda a cubrir mejor el espacio de búsqueda.

3. **Métodos de Selección:**
   - **Estado Estable (`sss`):** elige directamente a los individuos con mayor fitness. Converge rápido, pero puede reducir la diversidad.
   - **Ruleta (`rws`):** la probabilidad de selección es proporcional al fitness de cada individuo.
   - **Torneo (`tournament`):** se eligen subconjuntos aleatorios de individuos y compiten entre sí; gana el de mayor fitness. Buen equilibrio entre exploración y explotación.
   - **Ranking (`rank`):** ordena los individuos por aptitud y asigna probabilidades según su posición, evitando que un "superindividuo" domine prematuramente.

4. **Operador de Cruce (Crossover / Recombinación):**
   Combina dos padres para producir descendencia:
   - *Un punto (`single_point`):* corta ambos cromosomas en un punto aleatorio e intercambia las colas.
   - *Dos puntos (`two_points`):* intercambia el segmento comprendido entre dos puntos de corte.
   - *Uniforme (`uniform`):* decide gen por gen, de forma aleatoria, de cuál padre hereda cada alelo.
   - *Disperso (`scattered`):* genera hijos complementarios a partir de una máscara binaria aleatoria.

5. **Operador de Mutación:**
   Altera aleatoriamente uno o más genes de un individuo con una tasa controlada (`mutation_percent_genes`). Su papel es **evitar la convergencia prematura** en óptimos locales y explorar regiones nuevas del espacio de búsqueda.

6. **Elitismo (`keep_parents` / `keep_elitism`):**
   Garantiza que una o más de las mejores soluciones de la generación actual pasen intactas a la siguiente generación sin sufrir cruce ni mutación, evitando perder el mejor avance encontrado.

7. **Exploración vs. Explotación:**
   - *Exploración:* buscar en regiones nuevas del espacio de soluciones (favorecida por la mutación, poblaciones grandes y selección diversa).
   - *Explotación:* refinar soluciones prometedoras ya encontradas (favorecida por selección exigente, cruce y elitismo).
   El éxito de un algoritmo genético depende de equilibrar ambos factores.

8. **Criterios de parada:**
   El algoritmo termina cuando se cumple alguna condición: alcanzar un número máximo de generaciones (`num_generations`), superar un umbral de fitness deseado, o detectar estancamiento tras varias generaciones sin mejora.

---

## 3. Ciclo Evolutivo Paso a Paso

```text
1. Inicialización  ──► Crear población inicial aleatoria de N individuos
2. Evaluación      ──► Calcular el fitness de cada individuo
3. ¿Criterio de    ──► Sí: devolver la mejor solución encontrada
    parada?        ──► No: continuar al paso 4
4. Selección       ──► Elegir los padres más aptos
5. Cruce           ──► Combinar padres para generar hijos (herencia)
6. Mutación        ──► Alterar aleatoriamente algunos genes (variación)
7. Reemplazo       ──► Formar la nueva generación (con elitismo opcional)
                       y volver al paso 2
```

---

## 4. Explicación del Problema y del Código en PyGAD

### El problema a resolver
Se busca encontrar un vector de 6 pesos reales $w = [w_1, w_2, w_3, w_4, w_5, w_6]$ que satisfaga la ecuación lineal:

$$y = w_1(4) + w_2(-2) + w_3(3.5) + w_4(5) + w_5(-11) + w_6(-4.7) = 44$$

Este es un problema de optimización continua con infinitas soluciones posibles (1 ecuación con 6 incógnitas), ideal para ilustrar cómo un algoritmo genético navega un espacio multidimensional hasta converger a una solución de error prácticamente nulo.

### Componentes clave del código (`PyGAD`)
1. **Datos de entrada:** `function_inputs = [4, -2, 3.5, 5, -11, -4.7]` y `desired_output = 44`.
2. **Función de aptitud (`fitness_func`):**
   ```python
   output = numpy.sum(solution * function_inputs)
   fitness = 1.0 / (numpy.abs(output - desired_output) + 0.000001)
   ```
   Invierte el error absoluto para que un error menor produzca un fitness mayor, añadiendo un $\varepsilon = 10^{-6}$ para prevenir división por cero (fitness máximo teórico: $1{,}000{,}000$).
3. **Callback (`on_generation`):** reporta cada 10 generaciones el número de generación, el mejor fitness y la salida obtenida.
4. **Instanciación (`pygad.GA`):** configura 100 generaciones, población de 10 individuos, 4 padres en reproducción, 6 genes inicializados en $[-2, 5]$, selección `sss`, elitismo de 1 padre (`keep_parents=1`), cruce `single_point`, mutación `random` al 15% y semilla `random_seed=42` para reproducibilidad.
5. **Ejecución y visualización:** `ga_instance.run()` ejecuta la evolución, `best_solution()` extrae el mejor cromosoma y `plot_fitness()` grafica el progreso del fitness a lo largo de las generaciones.

---

## 5. Resultados de la Ejecución Real (`random_seed=42`)

Al ejecutar el código con Python y `PyGAD`, se obtuvo la siguiente evolución:

| Generación | Mejor Fitness | Salida Predicha ($y$) | Error Absoluto |
| :---: | :---: | :---: | :---: |
| 10 | 7.795376 | 44.1283 | 0.1283 |
| 20 | 112.230340 | 44.0089 | 0.0089 |
| 30 – 50 | 112.230340 | 44.0089 | 0.0089 |
| 60 – 100 | 297.017811 | 44.0034 | 0.003366 |

### Mejor solución encontrada
- **Mejores pesos ($w$):** `[0.6218, 5.6157, 2.8344, 2.3084, -2.3928, -1.0562]`
- **Salida predicha ($y$):** `44.0034` (objetivo: `44`)
- **Error absoluto:** `0.003366` (error relativo de ~`0.00765%`)
- **Fitness final:** `297.017811`

### Observaciones técnicas importantes de PyGAD
1. **Ajuste automático de mutación:** Con 6 genes y `mutation_percent_genes=15`, el 15% equivale a $0.9 < 1$ gen; PyGAD lo ajusta automáticamente a `mutation_num_genes=1` (se muta 1 gen por descendiente).
2. **Prioridad de elitismo:** En versiones actuales de PyGAD, `keep_elitism=1` (por defecto) tiene prioridad sobre `keep_parents=1`, asegurando que el mejor individuo de cada generación sobreviva intacto.
3. **Estancamiento en mesetas:** Entre las generaciones 20–50 y 60–100 el fitness permanece estable hasta que una mutación favorable genera un salto de precisión.
