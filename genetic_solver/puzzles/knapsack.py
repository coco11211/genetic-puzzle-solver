"""Knapsack problem solver using genetic algorithms."""

import numpy as np
from typing import List, Tuple, Optional
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.fitness_function import ConstrainedFitness
from genetic_solver.operators.crossover import uniform_crossover, single_point_crossover
from genetic_solver.operators.mutation import bit_flip_mutation
from genetic_solver.selection.tournament import create_tournament_selector


class KnapsackFitness(ConstrainedFitness):
    """Fitness function for Knapsack problem with constraint handling."""

    def __init__(
        self,
        weights: List[float],
        values: List[float],
        capacity: float,
        penalty_coefficient: float = 1000.0
    ):
        """
        Initialize Knapsack fitness.

        Args:
            weights: Item weights
            values: Item values
            capacity: Knapsack capacity
            penalty_coefficient: Penalty for constraint violations
        """
        super().__init__(maximize=True, penalty_coefficient=penalty_coefficient)
        self.weights = np.array(weights)
        self.values = np.array(values)
        self.capacity = capacity
        self.n_items = len(weights)

    def evaluate_base_fitness(self, genome: np.ndarray) -> float:
        """
        Evaluate value of items in knapsack.

        Args:
            genome: Binary array (1 = item included, 0 = not included)

        Returns:
            Total value of selected items
        """
        genome = np.array(genome, dtype=int)
        return float(np.sum(genome * self.values))

    def evaluate_constraints(self, genome: np.ndarray) -> List[float]:
        """
        Evaluate capacity constraint.

        Args:
            genome: Binary array

        Returns:
            List with single constraint violation value
        """
        genome = np.array(genome, dtype=int)
        total_weight = np.sum(genome * self.weights)
        violation = max(0, total_weight - self.capacity)
        return [violation]


class KnapsackSolver:
    """
    Genetic algorithm solver for 0-1 Knapsack Problem.

    The Knapsack problem is to select items with maximum value
    without exceeding the knapsack capacity.
    """

    def __init__(
        self,
        weights: List[float],
        values: List[float],
        capacity: float,
        population_size: int = 200,
        max_generations: int = 500,
        elite_size: int = 20,
    ):
        """
        Initialize Knapsack solver.

        Args:
            weights: Item weights
            values: Item values
            capacity: Knapsack capacity
            population_size: GA population size
            max_generations: Maximum generations
            elite_size: Number of elite individuals
        """
        self.weights = weights
        self.values = values
        self.capacity = capacity
        self.n_items = len(weights)

        self.fitness_func = KnapsackFitness(weights, values, capacity)

        # Create GA
        self.ga = GeneticAlgorithm(
            fitness_function=self.fitness_func,
            population_size=population_size,
            elite_size=elite_size,
            max_generations=max_generations,
            mutation_rate=0.02,
            crossover_rate=0.9,
            adaptive_mutation=True,
            verbose=True,
        )

        # Set operators
        self.ga.set_selection(create_tournament_selector(tournament_size=3))
        self.ga.set_crossover(uniform_crossover)
        self.ga.set_mutation(lambda g, r: bit_flip_mutation(g, r))

    def _generate_random_solution(self) -> np.ndarray:
        """
        Generate a random binary solution.

        Returns:
            Binary array of item selections
        """
        # Start with random selection
        solution = np.random.randint(0, 2, size=self.n_items)

        # Repair if over capacity
        while np.sum(solution * self.weights) > self.capacity:
            # Remove random item
            selected = np.where(solution == 1)[0]
            if len(selected) > 0:
                remove_idx = np.random.choice(selected)
                solution[remove_idx] = 0
            else:
                break

        return solution

    def solve(self) -> Tuple[np.ndarray, float, float]:
        """
        Solve the Knapsack problem.

        Returns:
            Tuple of (solution, total value, total weight)
        """
        print(f"Solving Knapsack problem with {self.n_items} items...")

        # Initialize population
        self.ga.initialize_population(self._generate_random_solution)

        # Run GA
        best = self.ga.run()

        # Calculate total value and weight
        solution = np.array(best.genome, dtype=int)
        total_value = float(np.sum(solution * self.values))
        total_weight = float(np.sum(solution * self.weights))

        return solution, total_value, total_weight

    def verify_solution(self, solution: np.ndarray) -> bool:
        """
        Verify if a solution satisfies the capacity constraint.

        Args:
            solution: Binary array to verify

        Returns:
            True if valid, False otherwise
        """
        solution = np.array(solution, dtype=int)

        # Check if binary
        if not np.all((solution == 0) | (solution == 1)):
            return False

        # Check capacity
        total_weight = np.sum(solution * self.weights)
        return total_weight <= self.capacity

    def get_selected_items(self, solution: np.ndarray) -> List[int]:
        """
        Get indices of selected items.

        Args:
            solution: Binary solution array

        Returns:
            List of selected item indices
        """
        return list(np.where(solution == 1)[0])

    @staticmethod
    def generate_random_instance(
        n_items: int,
        weight_range: Tuple[float, float] = (1, 50),
        value_range: Tuple[float, float] = (1, 100),
        capacity_ratio: float = 0.5
    ) -> Tuple[List[float], List[float], float]:
        """
        Generate a random Knapsack instance.

        Args:
            n_items: Number of items
            weight_range: (min, max) weight values
            value_range: (min, max) value values
            capacity_ratio: Capacity as ratio of total weight

        Returns:
            Tuple of (weights, values, capacity)
        """
        weights = np.random.uniform(weight_range[0], weight_range[1], n_items)
        values = np.random.uniform(value_range[0], value_range[1], n_items)
        capacity = np.sum(weights) * capacity_ratio

        return weights.tolist(), values.tolist(), float(capacity)

    def get_statistics(self):
        """Get solver statistics."""
        return self.ga.get_statistics()
