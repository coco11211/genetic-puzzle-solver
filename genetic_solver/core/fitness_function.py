"""Base fitness function class for puzzle evaluation."""

from abc import ABC, abstractmethod
from typing import Any, List, Optional, Tuple


class FitnessFunction(ABC):
    """
    Abstract base class for fitness functions.

    Subclasses should implement the evaluate method to compute
    fitness for a given solution genome.
    """

    def __init__(self, maximize: bool = True):
        """
        Initialize the fitness function.

        Args:
            maximize: If True, higher fitness is better. If False, lower is better.
        """
        self.maximize = maximize
        self.evaluation_count = 0

    @abstractmethod
    def evaluate(self, genome: Any) -> float:
        """
        Evaluate the fitness of a genome.

        Args:
            genome: The solution encoding to evaluate

        Returns:
            Fitness value (higher is better if maximize=True)
        """
        pass

    def __call__(self, genome: Any) -> float:
        """
        Make the fitness function callable.

        Args:
            genome: The solution encoding to evaluate

        Returns:
            Fitness value
        """
        self.evaluation_count += 1
        fitness = self.evaluate(genome)
        if not self.maximize:
            fitness = -fitness
        return fitness

    def reset_counter(self) -> None:
        """Reset the evaluation counter."""
        self.evaluation_count = 0

    def get_evaluation_count(self) -> int:
        """Get the number of fitness evaluations performed."""
        return self.evaluation_count


class MultiObjectiveFitness(FitnessFunction):
    """
    Multi-objective fitness function for NSGA-II.

    Returns multiple objective values instead of a single fitness.
    """

    def __init__(self, objectives: List[str]):
        """
        Initialize multi-objective fitness.

        Args:
            objectives: Names of the objectives to optimize
        """
        super().__init__(maximize=True)
        self.objectives = objectives

    @abstractmethod
    def evaluate_objectives(self, genome: Any) -> List[float]:
        """
        Evaluate all objectives for a genome.

        Args:
            genome: The solution encoding to evaluate

        Returns:
            List of objective values (higher is better for each)
        """
        pass

    def evaluate(self, genome: Any) -> float:
        """
        Single fitness evaluation (returns weighted sum of objectives).

        Args:
            genome: The solution encoding to evaluate

        Returns:
            Weighted sum of objectives
        """
        objectives = self.evaluate_objectives(genome)
        return sum(objectives) / len(objectives)


class ConstrainedFitness(FitnessFunction):
    """
    Fitness function with constraint handling.

    Penalties are applied for constraint violations.
    """

    def __init__(self, maximize: bool = True, penalty_coefficient: float = 1000.0):
        """
        Initialize constrained fitness function.

        Args:
            maximize: If True, higher fitness is better
            penalty_coefficient: Multiplier for constraint violations
        """
        super().__init__(maximize=maximize)
        self.penalty_coefficient = penalty_coefficient

    @abstractmethod
    def evaluate_base_fitness(self, genome: Any) -> float:
        """Evaluate base fitness without constraints."""
        pass

    @abstractmethod
    def evaluate_constraints(self, genome: Any) -> List[float]:
        """
        Evaluate constraint violations.

        Returns:
            List of constraint violations (0 = satisfied, positive = violated)
        """
        pass

    def evaluate(self, genome: Any) -> float:
        """
        Evaluate fitness with constraint penalties.

        Args:
            genome: The solution encoding to evaluate

        Returns:
            Fitness value with penalties applied
        """
        base_fitness = self.evaluate_base_fitness(genome)
        violations = self.evaluate_constraints(genome)
        penalty = sum(violations) * self.penalty_coefficient

        if self.maximize:
            return base_fitness - penalty
        else:
            return base_fitness + penalty
