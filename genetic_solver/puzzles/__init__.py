"""Puzzle implementations using genetic algorithms."""

from genetic_solver.puzzles.sudoku import SudokuSolver
from genetic_solver.puzzles.nqueens import NQueensSolver
from genetic_solver.puzzles.tsp import TSPSolver
from genetic_solver.puzzles.knapsack import KnapsackSolver
from genetic_solver.puzzles.graph_coloring import GraphColoringSolver

__all__ = [
    "SudokuSolver",
    "NQueensSolver",
    "TSPSolver",
    "KnapsackSolver",
    "GraphColoringSolver",
]
