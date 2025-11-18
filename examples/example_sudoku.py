"""Example: Solving Sudoku puzzles with genetic algorithms."""

import numpy as np
from genetic_solver.puzzles.sudoku import SudokuSolver
from genetic_solver.visualization.plotter import GAPlotter


def main():
    """Solve a Sudoku puzzle and visualize the results."""

    # Example Sudoku puzzle (0 = empty cell)
    puzzle = np.array([
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ])

    print("Original Sudoku Puzzle:")
    print(puzzle)
    print()

    # Create solver
    solver = SudokuSolver(
        initial_grid=puzzle,
        variant='standard',
        population_size=1000,
        max_generations=5000,
        elite_size=50
    )

    # Solve
    solution, fitness = solver.solve()

    print("\nSolution:")
    print(solution)
    print(f"\nFitness Score: {fitness}")

    # Verify solution
    is_valid = solver.verify_solution(solution)
    print(f"Valid Solution: {is_valid}")

    # Visualize statistics
    stats = solver.get_statistics()
    plotter = GAPlotter()

    print("\nGenerating visualizations...")
    plotter.plot_comprehensive_stats(
        stats,
        save_path='examples/output/sudoku_stats.png',
        show=False
    )
    print("Statistics saved to examples/output/sudoku_stats.png")


if __name__ == "__main__":
    main()
