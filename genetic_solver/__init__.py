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
- Windows 11 GUI and CLI applications
"""

__version__ = "1.0.0"
__author__ = "Genetic Algorithm Research Team"
__license__ = "MIT"

from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population

# Initialize configuration and logging
try:
    from genetic_solver.config import get_config
    from genetic_solver.logger import get_logger

    # Initialize config
    _config = get_config()

    # Initialize logger
    _logger = get_logger(__name__)
    _logger.info(f"Genetic Puzzle Solver v{__version__} initialized")
except ImportError:
    # Gracefully handle if config/logger not available
    pass

__all__ = [
    "GeneticAlgorithm",
    "Individual",
    "Population",
]
