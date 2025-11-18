"""N-Queens problem solver using genetic algorithms."""

import numpy as np
from typing import List, Tuple
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.operators.crossover import order_crossover, pmx_crossover
from genetic_solver.operators.mutation import swap_mutation, inversion_mutation
from genetic_solver.selection.tournament import create_tournament_selector


class NQueensFitness(FitnessFunction):
    """Fitness function for N-Queens problem."""

    def __init__(self, n: int):
        """
        Initialize N-Queens fitness.

        Args:
            n: Board size (number of queens)
        """
        super().__init__(maximize=True)
        self.n = n
        # Maximum conflicts = n*(n-1)/2 for rows + n*(n-1)/2 for diagonals
        self.max_fitness = n * (n - 1)

    def evaluate(self, genome: List[int]) -> float:
        """
        Evaluate N-Queens solution.

        Genome is a permutation where genome[i] = row of queen in column i.
        Fitness = max_conflicts - number_of_conflicts

        Args:
            genome: Queen positions (permutation)

        Returns:
            Fitness score (higher is better)
        """
        n = len(genome)
        conflicts = 0

        # Count diagonal conflicts (row conflicts are 0 due to permutation)
        for i in range(n):
            for j in range(i + 1, n):
                # Check if queens are on same diagonal
                if abs(genome[i] - genome[j]) == abs(i - j):
                    conflicts += 1

        fitness = self.max_fitness - conflicts
        return fitness


class NQueensSolver:
    """
    Genetic algorithm solver for N-Queens problem.

    The N-Queens problem is to place N queens on an NxN chessboard
    such that no two queens attack each other.
    """

    def __init__(
        self,
        n: int = 8,
        population_size: int = 200,
        max_generations: int = 1000,
        elite_size: int = 20,
    ):
        """
        Initialize N-Queens solver.

        Args:
            n: Board size (number of queens)
            population_size: GA population size
            max_generations: Maximum generations
            elite_size: Number of elite individuals
        """
        self.n = n
        self.fitness_func = NQueensFitness(n)

        # Create GA
        self.ga = GeneticAlgorithm(
            fitness_function=self.fitness_func,
            population_size=population_size,
            elite_size=elite_size,
            max_generations=max_generations,
            mutation_rate=0.1,
            crossover_rate=0.9,
            adaptive_mutation=True,
            verbose=True,
        )

        # Set operators
        self.ga.set_selection(create_tournament_selector(tournament_size=3))
        self.ga.set_crossover(pmx_crossover)
        self.ga.set_mutation(lambda g, r: swap_mutation(g, r))

    def _generate_random_solution(self) -> List[int]:
        """
        Generate a random permutation of queen positions.

        Returns:
            Random permutation of [0, 1, ..., n-1]
        """
        return list(np.random.permutation(self.n))

    def solve(self) -> Tuple[List[int], float]:
        """
        Solve the N-Queens problem.

        Returns:
            Tuple of (solution, fitness score)
        """
        print(f"Solving {self.n}-Queens problem...")

        # Initialize population
        self.ga.initialize_population(self._generate_random_solution)

        # Run GA
        best = self.ga.run()

        return best.genome, best.fitness

    def verify_solution(self, solution: List[int]) -> bool:
        """
        Verify if a solution is valid (no conflicts).

        Args:
            solution: Queen positions to verify

        Returns:
            True if valid, False otherwise
        """
        n = len(solution)

        # Check if it's a valid permutation
        if sorted(solution) != list(range(n)):
            return False

        # Check for diagonal conflicts
        for i in range(n):
            for j in range(i + 1, n):
                if abs(solution[i] - solution[j]) == abs(i - j):
                    return False

        return True

    def visualize_solution(self, solution: List[int]) -> str:
        """
        Create a text visualization of the solution.

        Args:
            solution: Queen positions

        Returns:
            String representation of the board
        """
        board = []
        for row in range(self.n):
            line = []
            for col in range(self.n):
                if solution[col] == row:
                    line.append('Q')
                else:
                    line.append('.')
            board.append(' '.join(line))

        return '\n'.join(board)

    def get_statistics(self):
        """Get solver statistics."""
        return self.ga.get_statistics()
