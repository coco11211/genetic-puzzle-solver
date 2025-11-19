"""Command-line interface for Genetic Puzzle Solver."""

import argparse
import sys
import json
import numpy as np
from pathlib import Path
from typing import Optional
import time

try:
    from genetic_solver.puzzles.sudoku import SudokuSolver
    from genetic_solver.puzzles.nqueens import NQueensSolver
    from genetic_solver.puzzles.tsp import TSPSolver
    from genetic_solver.puzzles.knapsack import KnapsackSolver
    from genetic_solver.puzzles.graph_coloring import GraphColoringSolver
    from genetic_solver.visualization.plotter import GAPlotter
    from genetic_solver.gui.main_window import GeneticSolverApp
except ImportError as e:
    print(f"Warning: Some modules could not be imported: {e}")


class CLI:
    """Command-line interface handler."""

    def __init__(self):
        self.parser = self.create_parser()

    def create_parser(self):
        """Create argument parser."""
        parser = argparse.ArgumentParser(
            prog='genetic-solver',
            description='Genetic Algorithm Puzzle Solver - Windows 11 Edition',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Launch GUI
  genetic-solver gui

  # Solve 8-Queens
  genetic-solver nqueens --size 8 --population 500

  # Solve Sudoku from file
  genetic-solver sudoku --input puzzle.json

  # Solve TSP with 20 cities
  genetic-solver tsp --cities 20 --visualize

  # Run benchmarks
  genetic-solver benchmark --puzzle nqueens --sizes 8,12,16

For more information, visit: https://github.com/yourusername/genetic-puzzle-solver
            """
        )

        parser.add_argument('--version', action='version', version='%(prog)s 1.0.0')

        subparsers = parser.add_subparsers(dest='command', help='Command to execute')

        # GUI command
        gui_parser = subparsers.add_parser('gui', help='Launch graphical user interface')

        # Sudoku command
        sudoku_parser = subparsers.add_parser('sudoku', help='Solve Sudoku puzzle')
        sudoku_parser.add_argument('--input', '-i', type=str, help='Input file (JSON or text)')
        sudoku_parser.add_argument('--output', '-o', type=str, help='Output file')
        sudoku_parser.add_argument('--population', '-p', type=int, default=1000, help='Population size')
        sudoku_parser.add_argument('--generations', '-g', type=int, default=5000, help='Max generations')
        sudoku_parser.add_argument('--visualize', '-v', action='store_true', help='Show visualization')

        # N-Queens command
        nqueens_parser = subparsers.add_parser('nqueens', help='Solve N-Queens problem')
        nqueens_parser.add_argument('--size', '-n', type=int, required=True, help='Board size (N)')
        nqueens_parser.add_argument('--population', '-p', type=int, default=500, help='Population size')
        nqueens_parser.add_argument('--generations', '-g', type=int, default=1000, help='Max generations')
        nqueens_parser.add_argument('--output', '-o', type=str, help='Output file')
        nqueens_parser.add_argument('--visualize', '-v', action='store_true', help='Show visualization')

        # TSP command
        tsp_parser = subparsers.add_parser('tsp', help='Solve Traveling Salesman Problem')
        tsp_parser.add_argument('--cities', '-c', type=int, required=True, help='Number of cities')
        tsp_parser.add_argument('--input', '-i', type=str, help='Input file with city coordinates')
        tsp_parser.add_argument('--population', '-p', type=int, default=500, help='Population size')
        tsp_parser.add_argument('--generations', '-g', type=int, default=2000, help='Max generations')
        tsp_parser.add_argument('--output', '-o', type=str, help='Output file')
        tsp_parser.add_argument('--visualize', '-v', action='store_true', help='Show visualization')

        # Knapsack command
        knapsack_parser = subparsers.add_parser('knapsack', help='Solve 0-1 Knapsack problem')
        knapsack_parser.add_argument('--items', '-n', type=int, required=True, help='Number of items')
        knapsack_parser.add_argument('--capacity', '-c', type=int, required=True, help='Knapsack capacity')
        knapsack_parser.add_argument('--input', '-i', type=str, help='Input file with items')
        knapsack_parser.add_argument('--population', '-p', type=int, default=500, help='Population size')
        knapsack_parser.add_argument('--generations', '-g', type=int, default=1000, help='Max generations')
        knapsack_parser.add_argument('--output', '-o', type=str, help='Output file')

        # Graph Coloring command
        graph_parser = subparsers.add_parser('graph', help='Solve Graph Coloring problem')
        graph_parser.add_argument('--vertices', '-n', type=int, required=True, help='Number of vertices')
        graph_parser.add_argument('--colors', '-k', type=int, required=True, help='Number of colors')
        graph_parser.add_argument('--edge-prob', '-e', type=float, default=0.3, help='Edge probability')
        graph_parser.add_argument('--input', '-i', type=str, help='Input file with graph')
        graph_parser.add_argument('--population', '-p', type=int, default=500, help='Population size')
        graph_parser.add_argument('--output', '-o', type=str, help='Output file')

        # Benchmark command
        benchmark_parser = subparsers.add_parser('benchmark', help='Run benchmarks')
        benchmark_parser.add_argument('--puzzle', type=str, choices=['sudoku', 'nqueens', 'tsp', 'knapsack'],
                                      required=True, help='Puzzle type')
        benchmark_parser.add_argument('--sizes', type=str, help='Comma-separated sizes (e.g., 8,12,16)')
        benchmark_parser.add_argument('--runs', type=int, default=5, help='Number of runs per size')
        benchmark_parser.add_argument('--output', '-o', type=str, help='Output report file')

        return parser

    def run(self, args=None):
        """Run CLI with given arguments."""
        args = self.parser.parse_args(args)

        if not args.command:
            self.parser.print_help()
            return 0

        try:
            if args.command == 'gui':
                return self.launch_gui()
            elif args.command == 'sudoku':
                return self.solve_sudoku(args)
            elif args.command == 'nqueens':
                return self.solve_nqueens(args)
            elif args.command == 'tsp':
                return self.solve_tsp(args)
            elif args.command == 'knapsack':
                return self.solve_knapsack(args)
            elif args.command == 'graph':
                return self.solve_graph_coloring(args)
            elif args.command == 'benchmark':
                return self.run_benchmark(args)
            else:
                print(f"Unknown command: {args.command}")
                return 1
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            return 130
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)
            return 1

    def launch_gui(self):
        """Launch GUI application."""
        try:
            import tkinter as tk
            print("Launching GUI...")
            root = tk.Tk()
            app = GeneticSolverApp(root)
            root.mainloop()
            return 0
        except Exception as e:
            print(f"Failed to launch GUI: {e}")
            print("Make sure tkinter is installed properly.")
            return 1

    def solve_sudoku(self, args):
        """Solve Sudoku puzzle."""
        print("=" * 60)
        print("Sudoku Solver")
        print("=" * 60)

        # Load puzzle
        if args.input:
            puzzle = self.load_sudoku_from_file(args.input)
        else:
            # Use example puzzle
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
            print("Using example puzzle (use --input to specify custom puzzle)")

        print(f"\nInput Puzzle:")
        self.print_sudoku(puzzle)

        print(f"\nSolving with:")
        print(f"  Population: {args.population}")
        print(f"  Generations: {args.generations}")

        # Solve
        start_time = time.time()
        solver = SudokuSolver(puzzle, population_size=args.population, max_generations=args.generations)
        solution, fitness = solver.solve()
        elapsed_time = time.time() - start_time

        # Display results
        print(f"\nSolution found in {elapsed_time:.2f}s")
        print(f"Fitness: {fitness:.6f}")
        print(f"Valid: {solver.verify_solution(solution)}")

        print("\nSolution:")
        self.print_sudoku(solution)

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': 'sudoku',
                'input': puzzle.tolist(),
                'solution': solution.tolist(),
                'fitness': float(fitness),
                'time': elapsed_time,
                'valid': bool(solver.verify_solution(solution))
            })
            print(f"\nResults saved to {args.output}")

        # Visualize if requested
        if args.visualize:
            try:
                stats = solver.get_statistics()
                plotter = GAPlotter()
                plotter.plot_fitness_evolution(stats)
                print("\nVisualization displayed.")
            except Exception as e:
                print(f"Visualization failed: {e}")

        return 0

    def solve_nqueens(self, args):
        """Solve N-Queens problem."""
        print("=" * 60)
        print(f"{args.size}-Queens Problem")
        print("=" * 60)

        print(f"\nSolving with:")
        print(f"  Population: {args.population}")
        print(f"  Generations: {args.generations}")

        # Solve
        start_time = time.time()
        solver = NQueensSolver(n=args.size, population_size=args.population, max_generations=args.generations)
        solution, fitness = solver.solve()
        elapsed_time = time.time() - start_time

        # Display results
        print(f"\nSolution found in {elapsed_time:.2f}s")
        print(f"Fitness: {fitness:.6f}")
        print(f"Solution: {solution}")

        print("\nBoard Visualization:")
        print(solver.visualize_solution(solution))

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': 'nqueens',
                'n': args.size,
                'solution': solution.tolist() if isinstance(solution, np.ndarray) else list(solution),
                'fitness': float(fitness),
                'time': elapsed_time
            })
            print(f"\nResults saved to {args.output}")

        # Visualize if requested
        if args.visualize:
            try:
                stats = solver.get_statistics()
                plotter = GAPlotter()
                plotter.plot_fitness_evolution(stats)
                print("\nVisualization displayed.")
            except Exception as e:
                print(f"Visualization failed: {e}")

        return 0

    def solve_tsp(self, args):
        """Solve TSP problem."""
        print("=" * 60)
        print(f"Traveling Salesman Problem - {args.cities} Cities")
        print("=" * 60)

        # Load or generate cities
        if args.input:
            cities = self.load_cities_from_file(args.input)
        else:
            print("Generating random cities...")
            cities = TSPSolver.generate_random_cities(args.cities)

        print(f"\nSolving with:")
        print(f"  Population: {args.population}")
        print(f"  Generations: {args.generations}")

        # Solve
        start_time = time.time()
        solver = TSPSolver(cities=cities, population_size=args.population, max_generations=args.generations)
        tour, distance = solver.solve()
        elapsed_time = time.time() - start_time

        # Display results
        print(f"\nSolution found in {elapsed_time:.2f}s")
        print(f"Tour Distance: {distance:.2f}")
        print(f"Tour: {tour}")

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': 'tsp',
                'cities': cities.tolist() if isinstance(cities, np.ndarray) else cities,
                'tour': tour.tolist() if isinstance(tour, np.ndarray) else list(tour),
                'distance': float(distance),
                'time': elapsed_time
            })
            print(f"\nResults saved to {args.output}")

        # Visualize if requested
        if args.visualize:
            try:
                stats = solver.get_statistics()
                plotter = GAPlotter()
                plotter.plot_fitness_evolution(stats)
                print("\nVisualization displayed.")
            except Exception as e:
                print(f"Visualization failed: {e}")

        return 0

    def solve_knapsack(self, args):
        """Solve Knapsack problem."""
        print("=" * 60)
        print(f"0-1 Knapsack Problem - {args.items} Items")
        print("=" * 60)

        # Load or generate items
        if args.input:
            weights, values = self.load_knapsack_from_file(args.input)
        else:
            print("Generating random items...")
            np.random.seed(42)
            weights = np.random.randint(1, args.capacity // 4, args.items)
            values = np.random.randint(10, 100, args.items)

        print(f"\nCapacity: {args.capacity}")
        print(f"Solving with:")
        print(f"  Population: {args.population}")
        print(f"  Generations: {args.generations}")

        # Solve
        start_time = time.time()
        solver = KnapsackSolver(
            weights=weights,
            values=values,
            capacity=args.capacity,
            population_size=args.population,
            max_generations=args.generations
        )
        solution, total_value = solver.solve()
        elapsed_time = time.time() - start_time

        total_weight = np.sum(weights[solution == 1])

        # Display results
        print(f"\nSolution found in {elapsed_time:.2f}s")
        print(f"Total Value: {total_value}")
        print(f"Total Weight: {total_weight}/{args.capacity}")
        print(f"Items Selected: {np.sum(solution)}/{args.items}")

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': 'knapsack',
                'weights': weights.tolist(),
                'values': values.tolist(),
                'capacity': args.capacity,
                'solution': solution.tolist(),
                'total_value': int(total_value),
                'total_weight': int(total_weight),
                'time': elapsed_time
            })
            print(f"\nResults saved to {args.output}")

        return 0

    def solve_graph_coloring(self, args):
        """Solve Graph Coloring problem."""
        print("=" * 60)
        print(f"Graph Coloring - {args.vertices} Vertices, {args.colors} Colors")
        print("=" * 60)

        # Load or generate graph
        if args.input:
            graph = self.load_graph_from_file(args.input)
        else:
            print(f"Generating random graph (edge probability: {args.edge_prob})...")
            graph = GraphColoringSolver.generate_random_graph(args.vertices, args.edge_prob)

        print(f"\nGraph has {len(graph)} edges")
        print(f"Solving with:")
        print(f"  Population: {args.population}")

        # Solve
        start_time = time.time()
        solver = GraphColoringSolver(
            graph=graph,
            num_colors=args.colors,
            population_size=args.population,
            max_generations=1000
        )
        coloring, num_conflicts = solver.solve()
        elapsed_time = time.time() - start_time

        # Display results
        print(f"\nSolution found in {elapsed_time:.2f}s")
        print(f"Number of Conflicts: {num_conflicts}")
        print(f"Valid Coloring: {'YES' if num_conflicts == 0 else 'NO'}")
        print(f"Colors Used: {len(set(coloring))}")

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': 'graph_coloring',
                'vertices': args.vertices,
                'colors': args.colors,
                'graph': graph,
                'coloring': coloring.tolist() if isinstance(coloring, np.ndarray) else list(coloring),
                'conflicts': int(num_conflicts),
                'time': elapsed_time
            })
            print(f"\nResults saved to {args.output}")

        return 0

    def run_benchmark(self, args):
        """Run benchmarks."""
        print("=" * 60)
        print(f"Benchmark: {args.puzzle.upper()}")
        print("=" * 60)

        sizes = [int(s) for s in args.sizes.split(',')] if args.sizes else self.get_default_sizes(args.puzzle)
        print(f"\nTesting sizes: {sizes}")
        print(f"Runs per size: {args.runs}")

        results = []

        for size in sizes:
            print(f"\n--- Size: {size} ---")
            size_results = []

            for run in range(args.runs):
                print(f"  Run {run + 1}/{args.runs}...", end=' ', flush=True)

                start_time = time.time()
                success = False

                try:
                    if args.puzzle == 'nqueens':
                        solver = NQueensSolver(n=size, population_size=500)
                        solution, fitness = solver.solve()
                        success = (fitness == 0)
                    elif args.puzzle == 'tsp':
                        cities = TSPSolver.generate_random_cities(size)
                        solver = TSPSolver(cities=cities, population_size=500)
                        tour, distance = solver.solve()
                        success = True
                    # Add other puzzles as needed

                    elapsed_time = time.time() - start_time
                    size_results.append({'time': elapsed_time, 'success': success})
                    print(f"{elapsed_time:.2f}s {'✓' if success else '✗'}")

                except Exception as e:
                    elapsed_time = time.time() - start_time
                    size_results.append({'time': elapsed_time, 'success': False})
                    print(f"Failed: {e}")

            # Calculate statistics
            times = [r['time'] for r in size_results]
            successes = sum(1 for r in size_results if r['success'])

            avg_time = np.mean(times)
            std_time = np.std(times)
            success_rate = successes / args.runs * 100

            results.append({
                'size': size,
                'avg_time': avg_time,
                'std_time': std_time,
                'success_rate': success_rate
            })

            print(f"  Average: {avg_time:.2f}s ± {std_time:.2f}s")
            print(f"  Success Rate: {success_rate:.1f}%")

        # Print summary
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"{'Size':<10} {'Avg Time':<15} {'Std Dev':<15} {'Success Rate':<15}")
        print("-" * 60)
        for r in results:
            print(f"{r['size']:<10} {r['avg_time']:<15.2f} {r['std_time']:<15.2f} {r['success_rate']:<15.1f}%")

        # Save if requested
        if args.output:
            self.save_result(args.output, {
                'puzzle': args.puzzle,
                'results': results
            })
            print(f"\nBenchmark results saved to {args.output}")

        return 0

    # Helper methods
    def print_sudoku(self, grid):
        """Print Sudoku grid."""
        for i, row in enumerate(grid):
            if i % 3 == 0 and i != 0:
                print("  " + "-" * 21)
            print("  ", end='')
            for j, val in enumerate(row):
                if j % 3 == 0 and j != 0:
                    print("| ", end='')
                print(f"{val} ", end='')
            print()

    def load_sudoku_from_file(self, filename):
        """Load Sudoku puzzle from file."""
        path = Path(filename)
        if path.suffix == '.json':
            with open(path, 'r') as f:
                data = json.load(f)
            return np.array(data)
        else:
            return np.loadtxt(filename, dtype=int)

    def load_cities_from_file(self, filename):
        """Load cities from file."""
        with open(filename, 'r') as f:
            data = json.load(f)
        return np.array(data)

    def load_knapsack_from_file(self, filename):
        """Load knapsack items from file."""
        with open(filename, 'r') as f:
            data = json.load(f)
        return np.array(data['weights']), np.array(data['values'])

    def load_graph_from_file(self, filename):
        """Load graph from file."""
        with open(filename, 'r') as f:
            data = json.load(f)
        return data['edges']

    def save_result(self, filename, data):
        """Save result to file."""
        path = Path(filename)
        if path.suffix == '.json':
            with open(path, 'w') as f:
                json.dump(data, f, indent=2)
        else:
            with open(path, 'w') as f:
                f.write(json.dumps(data, indent=2))

    def get_default_sizes(self, puzzle):
        """Get default sizes for benchmark."""
        defaults = {
            'sudoku': [9],
            'nqueens': [8, 12, 16],
            'tsp': [10, 20, 30],
            'knapsack': [50, 100, 200]
        }
        return defaults.get(puzzle, [10, 20, 30])


def main():
    """Main entry point for CLI."""
    cli = CLI()
    sys.exit(cli.run())


if __name__ == '__main__':
    main()
