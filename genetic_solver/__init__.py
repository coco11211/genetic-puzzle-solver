"""
Genetic Puzzle Solver
=====================

An advanced genetic algorithm framework for solving complex puzzles including:
- Sudoku and variants
- N-Queens Problem
- Traveling Salesman Problem (TSP)
- Knapsack Problem
- Graph Coloring

Features:
- Multiple selection strategies (Tournament, Roulette Wheel, Rank-based)
- Adaptive mutation rates
- Elitism strategies
- Island model for parallel GAs
- NSGA-II for multi-objective optimization
- Hybrid GA + local search
- Real-time visualization and statistics dashboard
- Comprehensive benchmarking suite
"""

__version__ = "1.0.0"
__author__ = "Genetic Algorithm Research Team"

from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population

__all__ = [
    "GeneticAlgorithm",
    "Individual",
    "Population",
]
