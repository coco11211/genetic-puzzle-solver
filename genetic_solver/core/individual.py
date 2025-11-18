"""Individual class representing a single solution in the population."""

from typing import Any, List, Optional, Tuple
import numpy as np
from copy import deepcopy


class Individual:
    """
    Represents a single solution (individual) in the genetic algorithm.

    Attributes:
        genome: The encoded solution representation
        fitness: The fitness score of this individual
        objectives: Multi-objective fitness values (for NSGA-II)
        rank: Pareto rank (for NSGA-II)
        crowding_distance: Crowding distance (for NSGA-II)
        age: Number of generations this individual has survived
    """

    def __init__(self, genome: Any, fitness: Optional[float] = None):
        """
        Initialize an individual.

        Args:
            genome: The solution encoding (can be list, array, or custom structure)
            fitness: Optional pre-computed fitness value
        """
        self.genome = genome
        self.fitness = fitness
        self.objectives: Optional[List[float]] = None
        self.rank: Optional[int] = None
        self.crowding_distance: float = 0.0
        self.age: int = 0
        self.domination_count: int = 0
        self.dominated_solutions: List['Individual'] = []

    def copy(self) -> 'Individual':
        """Create a deep copy of this individual."""
        new_individual = Individual(deepcopy(self.genome), self.fitness)
        new_individual.objectives = self.objectives.copy() if self.objectives else None
        new_individual.rank = self.rank
        new_individual.crowding_distance = self.crowding_distance
        new_individual.age = self.age
        return new_individual

    def dominates(self, other: 'Individual') -> bool:
        """
        Check if this individual dominates another (for multi-objective optimization).

        Args:
            other: Another individual to compare

        Returns:
            True if this individual dominates the other
        """
        if self.objectives is None or other.objectives is None:
            return False

        at_least_one_better = False
        for i in range(len(self.objectives)):
            if self.objectives[i] < other.objectives[i]:
                return False
            elif self.objectives[i] > other.objectives[i]:
                at_least_one_better = True

        return at_least_one_better

    def __lt__(self, other: 'Individual') -> bool:
        """Compare individuals by fitness (for sorting)."""
        if self.fitness is None:
            return False
        if other.fitness is None:
            return True
        return self.fitness > other.fitness  # Higher fitness is better

    def __repr__(self) -> str:
        """String representation of the individual."""
        return f"Individual(fitness={self.fitness}, age={self.age})"

    def get_genome_array(self) -> np.ndarray:
        """Convert genome to numpy array if it isn't already."""
        if isinstance(self.genome, np.ndarray):
            return self.genome
        return np.array(self.genome)
