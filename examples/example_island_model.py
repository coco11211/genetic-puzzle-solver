"""Example: Using Island Model for parallel genetic algorithms."""

import numpy as np
from genetic_solver.advanced.island_model import IslandModel
from genetic_solver.puzzles.nqueens import NQueensFitness
from genetic_solver.selection.tournament import create_tournament_selector
from genetic_solver.selection.roulette import create_roulette_selector
from genetic_solver.selection.rank_based import create_rank_selector
from genetic_solver.operators.crossover import pmx_crossover
from genetic_solver.operators.mutation import swap_mutation
from genetic_solver.visualization.plotter import GAPlotter


def main():
    """Solve N-Queens using Island Model."""

    n = 16  # 16-Queens problem
    print(f"Solving {n}-Queens problem using Island Model...")

    # Create island model
    island_model = IslandModel(
        num_islands=4,
        migration_interval=20,
        migration_size=3,
        topology='ring',
        n_jobs=-1  # Use all CPU cores
    )

    # Create fitness function
    fitness_func = NQueensFitness(n)

    # Initialize islands
    island_model.create_islands(
        fitness_function=fitness_func,
        population_size=100,
        elite_size=10,
        mutation_rate=0.1,
        max_generations=500
    )

    # Set different selection strategies for diversity
    selection_strategies = [
        create_tournament_selector(tournament_size=3),
        create_roulette_selector(),
        create_rank_selector(selection_pressure=1.5),
        create_tournament_selector(tournament_size=5)
    ]
    island_model.set_selection_strategies(selection_strategies)

    # Set crossover operators
    island_model.set_crossover_operators([pmx_crossover] * 4)

    # Set mutation operators
    island_model.set_mutation_operators([
        lambda g, r: swap_mutation(g, r)
    ] * 4)

    # Initialize populations
    def generate_solution():
        return list(np.random.permutation(n))

    island_model.initialize_populations(generate_solution)

    # Run island model
    print("\nRunning Island Model GA...")
    best = island_model.run(max_generations=300, verbose=True)

    print(f"\nBest solution found: {best.genome}")
    print(f"Fitness: {best.fitness}")

    # Verify solution
    from genetic_solver.puzzles.nqueens import NQueensSolver
    solver = NQueensSolver(n)
    is_valid = solver.verify_solution(best.genome)
    print(f"Valid solution: {is_valid}")

    # Visualize island statistics
    stats = island_model.get_statistics()
    plotter = GAPlotter()

    print("\nGenerating visualizations...")
    plotter.plot_island_comparison(
        stats,
        save_path='examples/output/island_model_stats.png',
        show=False
    )
    print("Island model statistics saved to examples/output/island_model_stats.png")


if __name__ == "__main__":
    main()
