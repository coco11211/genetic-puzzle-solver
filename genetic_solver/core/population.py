"""Population class for managing a collection of individuals."""

from typing import List, Callable, Optional
import numpy as np
from genetic_solver.core.individual import Individual


class Population:
    """
    Manages a collection of individuals in the genetic algorithm.

    Attributes:
        individuals: List of Individual objects
        size: Population size
        generation: Current generation number
    """

    def __init__(self, individuals: Optional[List[Individual]] = None, size: int = 100):
        """
        Initialize a population.

        Args:
            individuals: Optional list of initial individuals
            size: Target population size
        """
        self.individuals = individuals if individuals is not None else []
        self.size = size
        self.generation = 0
        self._fitness_history: List[float] = []
        self._diversity_history: List[float] = []

    def add_individual(self, individual: Individual) -> None:
        """Add an individual to the population."""
        self.individuals.append(individual)

    def get_best(self) -> Individual:
        """Get the individual with the highest fitness."""
        if not self.individuals:
            raise ValueError("Population is empty")
        return max(self.individuals, key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'))

    def get_worst(self) -> Individual:
        """Get the individual with the lowest fitness."""
        if not self.individuals:
            raise ValueError("Population is empty")
        return min(self.individuals, key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'))

    def get_average_fitness(self) -> float:
        """Calculate the average fitness of the population."""
        if not self.individuals:
            return 0.0
        valid_fitness = [ind.fitness for ind in self.individuals if ind.fitness is not None]
        return np.mean(valid_fitness) if valid_fitness else 0.0

    def get_fitness_std(self) -> float:
        """Calculate the standard deviation of fitness values."""
        if not self.individuals:
            return 0.0
        valid_fitness = [ind.fitness for ind in self.individuals if ind.fitness is not None]
        return np.std(valid_fitness) if valid_fitness else 0.0

    def calculate_diversity(self) -> float:
        """
        Calculate population diversity using genotype variance.

        Returns:
            Diversity metric (0 = no diversity, higher = more diverse)
        """
        if len(self.individuals) < 2:
            return 0.0

        try:
            genomes = np.array([ind.get_genome_array() for ind in self.individuals])
            # Calculate average pairwise distance
            diversity = np.mean(np.var(genomes, axis=0))
            return float(diversity)
        except Exception:
            # Fallback for non-numeric genomes
            return 0.0

    def sort_by_fitness(self, reverse: bool = True) -> None:
        """
        Sort individuals by fitness.

        Args:
            reverse: If True, sort in descending order (best first)
        """
        self.individuals.sort(key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'), reverse=reverse)

    def evaluate_fitness(self, fitness_func: Callable[[Any], float]) -> None:
        """
        Evaluate fitness for all individuals.

        Args:
            fitness_func: Function that takes a genome and returns fitness
        """
        for individual in self.individuals:
            if individual.fitness is None:
                individual.fitness = fitness_func(individual.genome)

    def get_elite(self, n: int) -> List[Individual]:
        """
        Get the top n individuals by fitness.

        Args:
            n: Number of elite individuals to return

        Returns:
            List of elite individuals
        """
        self.sort_by_fitness(reverse=True)
        return self.individuals[:n]

    def record_statistics(self) -> None:
        """Record current generation statistics."""
        self._fitness_history.append(self.get_average_fitness())
        self._diversity_history.append(self.calculate_diversity())

    def get_fitness_history(self) -> List[float]:
        """Get the history of average fitness values."""
        return self._fitness_history.copy()

    def get_diversity_history(self) -> List[float]:
        """Get the history of diversity values."""
        return self._diversity_history.copy()

    def increment_age(self) -> None:
        """Increment the age of all individuals."""
        for individual in self.individuals:
            individual.age += 1

    def __len__(self) -> int:
        """Return the number of individuals in the population."""
        return len(self.individuals)

    def __repr__(self) -> str:
        """String representation of the population."""
        return f"Population(size={len(self.individuals)}, generation={self.generation})"
