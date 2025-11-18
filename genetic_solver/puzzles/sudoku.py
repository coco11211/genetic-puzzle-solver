"""Sudoku solver using genetic algorithms."""

import numpy as np
from typing import List, Tuple, Optional
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.core.individual import Individual
from genetic_solver.operators.crossover import single_point_crossover, uniform_crossover
from genetic_solver.operators.mutation import swap_mutation
from genetic_solver.selection.tournament import create_tournament_selector


class SudokuFitness(FitnessFunction):
    """Fitness function for Sudoku puzzles."""

    def __init__(self, initial_grid: np.ndarray, variant: str = "standard"):
        """
        Initialize Sudoku fitness function.

        Args:
            initial_grid: Initial Sudoku grid (0 for empty cells)
            variant: Sudoku variant ('standard', 'diagonal', 'irregular')
        """
        super().__init__(maximize=True)
        self.initial_grid = initial_grid.copy()
        self.size = initial_grid.shape[0]
        self.box_size = int(np.sqrt(self.size))
        self.variant = variant
        self.fixed_cells = np.where(initial_grid != 0)

    def evaluate(self, genome: np.ndarray) -> float:
        """
        Evaluate Sudoku solution.

        Fitness is based on number of unique values in rows, columns, and boxes.

        Args:
            genome: Sudoku grid solution

        Returns:
            Fitness score (higher is better, max = 243 for 9x9)
        """
        grid = genome.reshape(self.size, self.size)
        fitness = 0.0

        # Check rows
        for i in range(self.size):
            fitness += len(np.unique(grid[i, :]))

        # Check columns
        for j in range(self.size):
            fitness += len(np.unique(grid[:, j]))

        # Check boxes
        for i in range(0, self.size, self.box_size):
            for j in range(0, self.size, self.box_size):
                box = grid[i:i+self.box_size, j:j+self.box_size]
                fitness += len(np.unique(box.flatten()))

        # Bonus for diagonal variant
        if self.variant == "diagonal":
            # Main diagonal
            fitness += len(np.unique(np.diag(grid))) * 0.5
            # Anti-diagonal
            fitness += len(np.unique(np.diag(np.fliplr(grid)))) * 0.5

        return fitness


class SudokuSolver:
    """
    Genetic algorithm solver for Sudoku puzzles.

    Supports multiple Sudoku variants:
    - Standard 9x9 Sudoku
    - Diagonal Sudoku (X-Sudoku)
    - Different sizes (4x4, 9x9, 16x16)
    """

    def __init__(
        self,
        initial_grid: np.ndarray,
        variant: str = "standard",
        population_size: int = 1000,
        max_generations: int = 10000,
        elite_size: int = 50,
    ):
        """
        Initialize Sudoku solver.

        Args:
            initial_grid: Initial Sudoku grid (0 for empty cells)
            variant: Sudoku variant ('standard', 'diagonal')
            population_size: GA population size
            max_generations: Maximum generations
            elite_size: Number of elite individuals
        """
        self.initial_grid = initial_grid.copy()
        self.size = initial_grid.shape[0]
        self.box_size = int(np.sqrt(self.size))
        self.variant = variant
        self.fixed_cells = np.where(initial_grid != 0)

        # Create fitness function
        self.fitness_func = SudokuFitness(initial_grid, variant)

        # Create GA
        self.ga = GeneticAlgorithm(
            fitness_function=self.fitness_func,
            population_size=population_size,
            elite_size=elite_size,
            max_generations=max_generations,
            mutation_rate=0.05,
            crossover_rate=0.95,
            adaptive_mutation=True,
            verbose=True,
        )

        # Set operators
        self.ga.set_selection(create_tournament_selector(tournament_size=5))
        self.ga.set_crossover(self._sudoku_crossover)
        self.ga.set_mutation(self._sudoku_mutation)

    def _generate_random_solution(self) -> np.ndarray:
        """
        Generate a random Sudoku solution respecting fixed cells.

        Returns:
            Random Sudoku grid
        """
        grid = self.initial_grid.copy().flatten()

        # Fill each empty cell with random value
        for i in range(len(grid)):
            if grid[i] == 0:
                grid[i] = np.random.randint(1, self.size + 1)

        return grid

    def _sudoku_crossover(
        self,
        parent1: np.ndarray,
        parent2: np.ndarray
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Custom crossover for Sudoku that respects fixed cells.

        Args:
            parent1: First parent
            parent2: Second parent

        Returns:
            Two offspring
        """
        # Use row-based crossover
        p1 = parent1.reshape(self.size, self.size)
        p2 = parent2.reshape(self.size, self.size)

        # Choose random rows from each parent
        child1 = np.zeros_like(p1)
        child2 = np.zeros_like(p2)

        for i in range(self.size):
            if np.random.random() < 0.5:
                child1[i, :] = p1[i, :]
                child2[i, :] = p2[i, :]
            else:
                child1[i, :] = p2[i, :]
                child2[i, :] = p1[i, :]

        return child1.flatten(), child2.flatten()

    def _sudoku_mutation(self, genome: np.ndarray, mutation_rate: float) -> np.ndarray:
        """
        Custom mutation for Sudoku that respects fixed cells.

        Args:
            genome: Genome to mutate
            mutation_rate: Mutation probability

        Returns:
            Mutated genome
        """
        mutated = genome.copy()

        for i in range(len(mutated)):
            # Skip fixed cells
            row = i // self.size
            col = i % self.size

            is_fixed = False
            for k in range(len(self.fixed_cells[0])):
                if self.fixed_cells[0][k] == row and self.fixed_cells[1][k] == col:
                    is_fixed = True
                    break

            if not is_fixed and np.random.random() < mutation_rate:
                mutated[i] = np.random.randint(1, self.size + 1)

        return mutated

    def solve(self) -> Tuple[np.ndarray, float]:
        """
        Solve the Sudoku puzzle.

        Returns:
            Tuple of (solution grid, fitness score)
        """
        print(f"Solving {self.size}x{self.size} Sudoku ({self.variant} variant)...")

        # Initialize population
        self.ga.initialize_population(self._generate_random_solution)

        # Run GA
        best = self.ga.run()

        # Reshape solution
        solution = best.genome.reshape(self.size, self.size)

        return solution, best.fitness

    def verify_solution(self, solution: np.ndarray) -> bool:
        """
        Verify if a solution is valid.

        Args:
            solution: Sudoku grid to verify

        Returns:
            True if valid, False otherwise
        """
        # Check all values are in valid range
        if np.any((solution < 1) | (solution > self.size)):
            return False

        # Check rows
        for i in range(self.size):
            if len(np.unique(solution[i, :])) != self.size:
                return False

        # Check columns
        for j in range(self.size):
            if len(np.unique(solution[:, j])) != self.size:
                return False

        # Check boxes
        for i in range(0, self.size, self.box_size):
            for j in range(0, self.size, self.box_size):
                box = solution[i:i+self.box_size, j:j+self.box_size]
                if len(np.unique(box.flatten())) != self.size:
                    return False

        # Check diagonals for diagonal variant
        if self.variant == "diagonal":
            if len(np.unique(np.diag(solution))) != self.size:
                return False
            if len(np.unique(np.diag(np.fliplr(solution)))) != self.size:
                return False

        return True

    def get_statistics(self):
        """Get solver statistics."""
        return self.ga.get_statistics()
