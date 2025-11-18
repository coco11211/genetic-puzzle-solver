"""Example: Benchmarking GA vs traditional solvers."""

import numpy as np
from genetic_solver.benchmarks.benchmark import Benchmark, BenchmarkRunner
from genetic_solver.benchmarks.traditional_solvers import (
    BacktrackingNQueens,
    GreedyGraphColoring
)
from genetic_solver.puzzles.nqueens import NQueensSolver
from genetic_solver.puzzles.graph_coloring import GraphColoringSolver


def nqueens_ga_solver(n):
    """GA solver for N-Queens."""
    solver = NQueensSolver(n, population_size=200, max_generations=500)
    solution, fitness = solver.solve()
    iterations = solver.ga.generation
    return solution, fitness, iterations


def nqueens_backtracking_solver(n):
    """Traditional backtracking solver for N-Queens."""
    return BacktrackingNQueens.solve(n)


def graph_coloring_ga_solver(problem):
    """GA solver for Graph Coloring."""
    adj_matrix, num_colors = problem
    solver = GraphColoringSolver(
        adjacency_matrix=adj_matrix,
        num_colors=num_colors,
        population_size=200,
        max_generations=500
    )
    coloring, conflicts, is_valid = solver.solve()
    quality = solver.fitness_func.evaluate(coloring)
    iterations = solver.ga.generation
    return coloring, quality, iterations


def graph_coloring_greedy_solver(problem):
    """Traditional greedy solver for Graph Coloring."""
    adj_matrix, num_colors = problem
    return GreedyGraphColoring.solve(adj_matrix, num_colors)


def main():
    """Run comprehensive benchmarks."""

    print("=" * 60)
    print("Genetic Algorithm Benchmark Suite")
    print("=" * 60)

    runner = BenchmarkRunner()

    # N-Queens Benchmark
    print("\n1. Setting up N-Queens benchmark...")
    nqueens_benchmark = Benchmark(
        name="N-Queens",
        problem_generator=lambda size: size
    )
    runner.add_benchmark(nqueens_benchmark)

    # Graph Coloring Benchmark
    print("2. Setting up Graph Coloring benchmark...")

    def graph_problem_generator(size):
        adj_matrix = GraphColoringSolver.generate_random_graph(
            size, edge_probability=0.3
        )
        num_colors = max(3, size // 3)
        return (adj_matrix, num_colors)

    graph_benchmark = Benchmark(
        name="Graph Coloring",
        problem_generator=graph_problem_generator
    )
    runner.add_benchmark(graph_benchmark)

    # Run N-Queens comparison
    print("\n" + "=" * 60)
    print("Running N-Queens Comparison")
    print("=" * 60)

    nqueens_solvers = {
        'GA': nqueens_ga_solver,
        'Backtracking': nqueens_backtracking_solver
    }

    results_df = runner.run_comparison(
        solvers=nqueens_solvers,
        problem_sizes=[8, 12],  # Keep sizes small for backtracking
        num_runs=3
    )

    # Run Graph Coloring comparison
    print("\n" + "=" * 60)
    print("Running Graph Coloring Comparison")
    print("=" * 60)

    graph_solvers = {
        'GA': graph_coloring_ga_solver,
        'Greedy': graph_coloring_greedy_solver
    }

    runner.benchmarks = [graph_benchmark]
    runner.run_comparison(
        solvers=graph_solvers,
        problem_sizes=[10, 20, 30],
        num_runs=3
    )

    # Generate summary
    print("\n" + "=" * 60)
    print("Benchmark Summary")
    print("=" * 60)
    summary = runner.get_comparative_summary()
    print(summary)

    # Save results
    print("\nSaving results...")
    runner.save_results('examples/output/benchmark_results.csv')
    runner.generate_report('examples/output/benchmark_report.md')

    print("\nBenchmark complete!")
    print("Results saved to examples/output/")


if __name__ == "__main__":
    main()
