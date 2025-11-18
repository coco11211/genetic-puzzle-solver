"""Benchmarking suite for genetic algorithm solvers."""

from genetic_solver.benchmarks.benchmark import Benchmark, BenchmarkRunner
from genetic_solver.benchmarks.traditional_solvers import (
    BacktrackingSudokuSolver,
    BacktrackingNQueens,
    BranchAndBoundTSP,
    DynamicProgrammingKnapsack,
    GreedyGraphColoring,
)

__all__ = [
    "Benchmark",
    "BenchmarkRunner",
    "BacktrackingSudokuSolver",
    "BacktrackingNQueens",
    "BranchAndBoundTSP",
    "DynamicProgrammingKnapsack",
    "GreedyGraphColoring",
]
