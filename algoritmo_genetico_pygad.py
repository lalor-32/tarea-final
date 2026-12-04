"""
Algoritmos Genéticos con PyGAD
Basado en el cuaderno de Google Colab de la tarea:
https://colab.research.google.com/drive/1vbEApKc15iZs1fvRocaPspyXq0iAOKln?usp=sharing

Objetivo:
Encontrar el vector de pesos w = [w1, w2, w3, w4, w5, w6] tal que:
    y = w1*x1 + w2*x2 + w3*x3 + w4*x4 + w5*x5 + w6*x6 = 44
con x = [4, -2, 3.5, 5, -11, -4.7].
"""

import os
import matplotlib
matplotlib.use("Agg")  # Backend sin interfaz gráfica para guardar imágenes automáticamente
import matplotlib.pyplot as plt
import numpy
import pygad

# 1. Datos del problema
function_inputs = [4, -2, 3.5, 5, -11, -4.7]
desired_output = 44

# Historial adicional para análisis y visualización
historial_salidas = []
historial_errores = []


# 2. Función de aptitud (fitness)
def fitness_func(ga_instance, solution, solution_idx):
    output = numpy.sum(solution * function_inputs)
    fitness = 1.0 / (numpy.abs(output - desired_output) + 0.000001)
    return fitness


# 3. Callback para imprimir progreso cada 10 generaciones
def on_generation(ga_instance):
    best_sol, best_fit, _ = ga_instance.best_solution()
    salida = numpy.sum(best_sol * function_inputs)
    historial_salidas.append(float(salida))
    historial_errores.append(float(abs(salida - desired_output)))

    if ga_instance.generations_completed % 10 == 0:
        print(
            f"Generación {ga_instance.generations_completed:3d} | "
            f"Mejor fitness: {best_fit:.6f} | "
            f"Salida: {salida:.4f}"
        )


def main():
    # 4. Configuración del algoritmo genético
    ga_instance = pygad.GA(
        num_generations=100,
        num_parents_mating=4,
        fitness_func=fitness_func,
        sol_per_pop=10,
        num_genes=len(function_inputs),
        init_range_low=-2,
        init_range_high=5,
        parent_selection_type="sss",
        keep_parents=1,
        crossover_type="single_point",
        mutation_type="random",
        mutation_percent_genes=15,
        on_generation=on_generation,
        random_seed=42,  # Para reproducibilidad
    )

    # 5. Ejecutar
    print("Iniciando evolución...\n")
    ga_instance.run()

    # 6. Resultados finales
    solution, solution_fitness, _ = ga_instance.best_solution()
    prediction = numpy.sum(numpy.array(function_inputs) * solution)

    print("\n" + "=" * 50)
    print("RESULTADO FINAL")
    print("=" * 50)
    print(f"Mejores pesos:        {numpy.round(solution, 4)}")
    print(f"Fitness:              {solution_fitness:.6f}")
    print(f"Salida predicha:      {prediction:.4f}")
    print(f"Objetivo:             {desired_output}")
    print(f"Error absoluto:       {abs(prediction - desired_output):.6f}")

    # Desglose término por término
    print("\nDesglose de la ecuación:")
    productos = numpy.array(function_inputs) * solution
    for i, (x_i, w_i, prod) in enumerate(zip(function_inputs, solution, productos), start=1):
        print(f"  w{i} * x{i} = ({w_i:+.4f}) * ({x_i:+.1f}) = {prod:+.4f}")
    print(f"  Suma total = {prediction:.6f}")

    # 7. Gráfica de evolución del fitness (PyGAD)
    out_dir = os.path.dirname(os.path.abspath(__file__))
    fig = ga_instance.plot_fitness(title="Evolución del Fitness (PyGAD)", linewidth=2)
    fig_path = os.path.join(out_dir, "evolucion_fitness.png")
    fig.savefig(fig_path, dpi=200, bbox_inches="tight")
    plt.close(fig)

    # Gráfica complementaria de convergencia para la presentación (Fitness + Salida)
    gens = list(range(1, len(historial_salidas) + 1))
    best_fitness_history = ga_instance.best_solutions_fitness[1:]

    fig2, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2), dpi=200)
    fig2.patch.set_facecolor("#F8FAFC")

    ax1.set_facecolor("#FFFFFF")
    ax1.plot(gens, best_fitness_history[: len(gens)], color="#1E40AF", linewidth=2.4)
    ax1.fill_between(gens, best_fitness_history[: len(gens)], color="#3B82F6", alpha=0.12)
    ax1.set_title("Evolución del Fitness por Generación", fontsize=11, fontweight="bold", color="#0F172A")
    ax1.set_xlabel("Generación", fontsize=9.5, color="#334155")
    ax1.set_ylabel("Fitness (1 / (|error| + 1e-6))", fontsize=9.5, color="#334155")
    ax1.grid(True, linestyle="--", alpha=0.35)

    ax2.set_facecolor("#FFFFFF")
    ax2.plot(gens, historial_salidas, color="#0D9488", linewidth=2.4, label="Salida predicha (y)")
    ax2.axhline(desired_output, color="#DC2626", linestyle="--", linewidth=1.8, label=f"Objetivo (y = {desired_output})")
    ax2.set_title("Convergencia hacia el Valor Objetivo", fontsize=11, fontweight="bold", color="#0F172A")
    ax2.set_xlabel("Generación", fontsize=9.5, color="#334155")
    ax2.set_ylabel("Salida calculada (y)", fontsize=9.5, color="#334155")
    ax2.legend(frameon=True, fontsize=8.5)
    ax2.grid(True, linestyle="--", alpha=0.35)

    plt.tight_layout()
    conv_path = os.path.join(out_dir, "convergencia_resultados.png")
    fig2.savefig(conv_path, dpi=200, bbox_inches="tight")
    plt.close(fig2)

    print(f"\nGráficas guardadas en:\n  - {fig_path}\n  - {conv_path}")


if __name__ == "__main__":
    main()
