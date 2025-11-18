"""Example: Solving Traveling Salesman Problem with genetic algorithms."""

import numpy as np
from genetic_solver.puzzles.tsp import TSPSolver
from genetic_solver.visualization.plotter import GAPlotter
import matplotlib.pyplot as plt


def visualize_tour(cities, tour, save_path=None):
    """Visualize the TSP tour."""
    fig, ax = plt.subplots(figsize=(10, 8))

    # Plot cities
    ax.scatter(cities[:, 0], cities[:, 1], c='red', s=100, zorder=2)

    # Plot tour
    for i in range(len(tour)):
        start = cities[tour[i]]
        end = cities[tour[(i + 1) % len(tour)]]
        ax.plot([start[0], end[0]], [start[1], end[1]],
                'b-', alpha=0.6, linewidth=2)

    # Label cities
    for i, (x, y) in enumerate(cities):
        ax.annotate(str(i), (x, y), fontsize=12, ha='center', va='bottom')

    ax.set_title('TSP Tour', fontsize=14, fontweight='bold')
    ax.set_xlabel('X Coordinate')
    ax.set_ylabel('Y Coordinate')
    ax.grid(True, alpha=0.3)

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    else:
        plt.show()

    plt.close()


def main():
    """Solve a TSP instance and visualize the results."""

    # Generate random cities
    np.random.seed(42)
    n_cities = 20
    cities = TSPSolver.generate_random_cities(n_cities, bounds=(0, 100))

    print(f"Solving TSP with {n_cities} cities...")
    print(f"City coordinates shape: {cities.shape}")

    # Create solver
    solver = TSPSolver(
        cities=cities,
        population_size=300,
        max_generations=2000,
        elite_size=30
    )

    # Solve
    tour, distance = solver.solve()

    print(f"\nBest tour: {tour}")
    print(f"Tour distance: {distance:.2f}")

    # Verify solution
    is_valid = solver.verify_solution(tour)
    print(f"Valid tour: {is_valid}")

    # Visualize tour
    print("\nGenerating tour visualization...")
    visualize_tour(cities, tour, save_path='examples/output/tsp_tour.png')
    print("Tour visualization saved to examples/output/tsp_tour.png")

    # Visualize statistics
    stats = solver.get_statistics()
    plotter = GAPlotter()

    print("Generating statistics visualization...")
    plotter.plot_comprehensive_stats(
        stats,
        save_path='examples/output/tsp_stats.png',
        show=False
    )
    print("Statistics saved to examples/output/tsp_stats.png")


if __name__ == "__main__":
    main()
