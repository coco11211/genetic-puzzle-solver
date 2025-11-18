"""Benchmarking framework for comparing solvers."""

import time
import numpy as np
from typing import Callable, Dict, List, Any, Tuple, Optional
import pandas as pd
from dataclasses import dataclass
import json


@dataclass
class BenchmarkResult:
    """Results from a benchmark run."""
    solver_name: str
    problem_name: str
    problem_size: int
    execution_time: float
    solution_quality: float
    iterations: int
    success: bool
    additional_metrics: Dict[str, Any]


class Benchmark:
    """
    Benchmarking framework for comparing different solvers.

    Measures:
    - Execution time
    - Solution quality
    - Success rate
    - Scalability
    - Convergence speed
    """

    def __init__(self, name: str, problem_generator: Callable):
        """
        Initialize benchmark.

        Args:
            name: Benchmark name
            problem_generator: Function to generate problem instances
        """
        self.name = name
        self.problem_generator = problem_generator
        self.results: List[BenchmarkResult] = []

    def run_solver(
        self,
        solver_func: Callable,
        solver_name: str,
        problem_size: int,
        num_runs: int = 5
    ) -> List[BenchmarkResult]:
        """
        Run a solver on generated problems.

        Args:
            solver_func: Function that solves the problem
            solver_name: Name of the solver
            problem_size: Size of problem instances
            num_runs: Number of runs to average

        Returns:
            List of benchmark results
        """
        run_results = []

        for run in range(num_runs):
            # Generate problem
            problem = self.problem_generator(problem_size)

            # Time the solver
            start_time = time.time()
            try:
                solution, quality, iterations = solver_func(problem)
                success = True
            except Exception as e:
                print(f"Solver {solver_name} failed on run {run + 1}: {str(e)}")
                solution = None
                quality = 0.0
                iterations = 0
                success = False

            execution_time = time.time() - start_time

            # Create result
            result = BenchmarkResult(
                solver_name=solver_name,
                problem_name=self.name,
                problem_size=problem_size,
                execution_time=execution_time,
                solution_quality=quality,
                iterations=iterations,
                success=success,
                additional_metrics={}
            )

            run_results.append(result)
            self.results.append(result)

        return run_results

    def get_summary(self) -> pd.DataFrame:
        """
        Get summary statistics of benchmark results.

        Returns:
            DataFrame with summary statistics
        """
        if not self.results:
            return pd.DataFrame()

        # Convert results to DataFrame
        data = []
        for result in self.results:
            data.append({
                'Solver': result.solver_name,
                'Problem': result.problem_name,
                'Size': result.problem_size,
                'Time': result.execution_time,
                'Quality': result.solution_quality,
                'Iterations': result.iterations,
                'Success': result.success
            })

        df = pd.DataFrame(data)

        # Calculate summary statistics
        summary = df.groupby(['Solver', 'Size']).agg({
            'Time': ['mean', 'std', 'min', 'max'],
            'Quality': ['mean', 'std', 'min', 'max'],
            'Iterations': ['mean', 'std'],
            'Success': 'mean'
        }).round(4)

        return summary


class BenchmarkRunner:
    """
    Runner for executing multiple benchmarks and comparing solvers.

    Features:
    - Multiple problem types
    - Multiple solvers
    - Scalability testing
    - Statistical analysis
    - Report generation
    """

    def __init__(self):
        """Initialize benchmark runner."""
        self.benchmarks: List[Benchmark] = []
        self.all_results: List[BenchmarkResult] = []

    def add_benchmark(self, benchmark: Benchmark):
        """Add a benchmark to the runner."""
        self.benchmarks.append(benchmark)

    def run_comparison(
        self,
        solvers: Dict[str, Callable],
        problem_sizes: List[int],
        num_runs: int = 5
    ) -> pd.DataFrame:
        """
        Run comparison of multiple solvers.

        Args:
            solvers: Dictionary of {solver_name: solver_function}
            problem_sizes: List of problem sizes to test
            num_runs: Number of runs per configuration

        Returns:
            DataFrame with comparison results
        """
        print("Starting benchmark comparison...")
        print(f"Solvers: {list(solvers.keys())}")
        print(f"Problem sizes: {problem_sizes}")
        print(f"Runs per configuration: {num_runs}\n")

        for benchmark in self.benchmarks:
            print(f"\nBenchmark: {benchmark.name}")
            print("-" * 50)

            for size in problem_sizes:
                print(f"\nProblem size: {size}")

                for solver_name, solver_func in solvers.items():
                    print(f"  Running {solver_name}...", end=" ")

                    results = benchmark.run_solver(
                        solver_func,
                        solver_name,
                        size,
                        num_runs
                    )

                    self.all_results.extend(results)

                    # Calculate average time
                    avg_time = np.mean([r.execution_time for r in results])
                    avg_quality = np.mean([r.solution_quality for r in results if r.success])
                    success_rate = sum([r.success for r in results]) / len(results)

                    print(f"Avg Time: {avg_time:.4f}s, "
                          f"Avg Quality: {avg_quality:.4f}, "
                          f"Success: {success_rate*100:.1f}%")

        # Generate summary
        summary = self._generate_summary()
        return summary

    def _generate_summary(self) -> pd.DataFrame:
        """Generate summary DataFrame from all results."""
        if not self.all_results:
            return pd.DataFrame()

        data = []
        for result in self.all_results:
            data.append({
                'Solver': result.solver_name,
                'Problem': result.problem_name,
                'Size': result.problem_size,
                'Time': result.execution_time,
                'Quality': result.solution_quality,
                'Iterations': result.iterations,
                'Success': result.success
            })

        df = pd.DataFrame(data)
        return df

    def get_comparative_summary(self) -> pd.DataFrame:
        """Get comparative summary across all benchmarks."""
        df = self._generate_summary()

        if df.empty:
            return df

        summary = df.groupby(['Problem', 'Solver', 'Size']).agg({
            'Time': ['mean', 'std'],
            'Quality': ['mean', 'std'],
            'Success': 'mean'
        }).round(4)

        return summary

    def save_results(self, filepath: str):
        """
        Save benchmark results to file.

        Args:
            filepath: Path to save results (CSV or JSON)
        """
        df = self._generate_summary()

        if filepath.endswith('.csv'):
            df.to_csv(filepath, index=False)
        elif filepath.endswith('.json'):
            df.to_json(filepath, orient='records', indent=2)
        else:
            raise ValueError("Filepath must end with .csv or .json")

        print(f"Results saved to {filepath}")

    def generate_report(self, filepath: str):
        """
        Generate a detailed benchmark report.

        Args:
            filepath: Path to save report (Markdown)
        """
        with open(filepath, 'w') as f:
            f.write("# Genetic Algorithm Benchmark Report\n\n")

            # Overall statistics
            f.write("## Overall Statistics\n\n")
            summary = self.get_comparative_summary()
            f.write(summary.to_markdown() + "\n\n")

            # Problem-specific results
            df = self._generate_summary()

            for problem in df['Problem'].unique():
                f.write(f"## {problem}\n\n")

                problem_df = df[df['Problem'] == problem]

                f.write("### Performance by Size\n\n")
                pivot = problem_df.pivot_table(
                    index='Size',
                    columns='Solver',
                    values='Time',
                    aggfunc='mean'
                ).round(4)
                f.write(pivot.to_markdown() + "\n\n")

                f.write("### Solution Quality by Size\n\n")
                pivot = problem_df.pivot_table(
                    index='Size',
                    columns='Solver',
                    values='Quality',
                    aggfunc='mean'
                ).round(4)
                f.write(pivot.to_markdown() + "\n\n")

        print(f"Report generated: {filepath}")
