"""Memetic Algorithm (Genetic Algorithm + Local Search)."""

from typing import Callable, Optional, List, Dict, Any
import numpy as np
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.individual import Individual
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.hybrid.local_search import hill_climbing, simulated_annealing
import time


class MemeticAlgorithm(GeneticAlgorithm):
    """
    Memetic Algorithm combining genetic algorithm with local search.

    Applies local search to individuals to improve solution quality.
    Also known as Hybrid Genetic Algorithm.
    """

    def __init__(
        self,
        fitness_function: FitnessFunction,
        local_search_method: str = "hill_climbing",
        local_search_rate: float = 0.1,
        local_search_iterations: int = 50,
        **ga_params
    ):
        """
        Initialize Memetic Algorithm.

        Args:
            fitness_function: Fitness function
            local_search_method: Local search method ('hill_climbing', 'simulated_annealing')
            local_search_rate: Probability of applying local search to an individual
            local_search_iterations: Iterations for local search
            **ga_params: Additional parameters for GeneticAlgorithm
        """
        super().__init__(fitness_function=fitness_function, **ga_params)

        self.local_search_method = local_search_method
        self.local_search_rate = local_search_rate
        self.local_search_iterations = local_search_iterations

        # Statistics
        self.stats['local_search_improvements'] = []
        self.stats['local_search_applications'] = []

    def _apply_local_search(self, individual: Individual) -> Individual:
        """
        Apply local search to an individual.

        Args:
            individual: Individual to improve

        Returns:
            Improved individual
        """
        if self.local_search_method == "hill_climbing":
            improved_genome, improved_fitness = hill_climbing(
                individual.genome,
                self.fitness_function,
                max_iterations=self.local_search_iterations
            )
        elif self.local_search_method == "simulated_annealing":
            improved_genome, improved_fitness = simulated_annealing(
                individual.genome,
                self.fitness_function,
                max_iterations=self.local_search_iterations
            )
        else:
            return individual

        # Create new individual with improved solution
        improved = Individual(improved_genome, improved_fitness)
        improved.age = individual.age

        return improved

    def evolve_generation(self) -> None:
        """Evolve one generation with local search."""
        # Call parent class evolution
        super().evolve_generation()

        # Apply local search to some individuals
        improvements = 0
        applications = 0

        for i in range(len(self.population.individuals)):
            if np.random.random() < self.local_search_rate:
                original_fitness = self.population.individuals[i].fitness
                self.population.individuals[i] = self._apply_local_search(
                    self.population.individuals[i]
                )
                applications += 1

                if self.population.individuals[i].fitness > original_fitness:
                    improvements += 1

        # Update statistics
        self.stats['local_search_improvements'].append(improvements)
        self.stats['local_search_applications'].append(applications)

        # Update best individual after local search
        current_best = self.population.get_best()
        if self.best_individual is None or current_best.fitness > self.best_individual.fitness:
            self.best_individual = current_best.copy()


class LamarckianGA(GeneticAlgorithm):
    """
    Lamarckian Genetic Algorithm.

    Local improvements are inherited (genotype is updated).
    """

    def __init__(
        self,
        fitness_function: FitnessFunction,
        local_optimizer: Callable,
        lamarckian_rate: float = 0.2,
        **ga_params
    ):
        """
        Initialize Lamarckian GA.

        Args:
            fitness_function: Fitness function
            local_optimizer: Local optimization function
            lamarckian_rate: Probability of applying local optimization
            **ga_params: Additional GA parameters
        """
        super().__init__(fitness_function=fitness_function, **ga_params)
        self.local_optimizer = local_optimizer
        self.lamarckian_rate = lamarckian_rate

    def evolve_generation(self) -> None:
        """Evolve with Lamarckian learning."""
        super().evolve_generation()

        # Apply local optimization and update genotypes
        for i in range(len(self.population.individuals)):
            if np.random.random() < self.lamarckian_rate:
                individual = self.population.individuals[i]
                improved_genome, improved_fitness = self.local_optimizer(
                    individual.genome,
                    self.fitness_function
                )

                # Update genotype (Lamarckian)
                individual.genome = improved_genome
                individual.fitness = improved_fitness


class BaldwinianGA(GeneticAlgorithm):
    """
    Baldwinian Genetic Algorithm.

    Local improvements affect fitness but not genotype.
    """

    def __init__(
        self,
        fitness_function: FitnessFunction,
        local_optimizer: Callable,
        baldwinian_rate: float = 0.2,
        **ga_params
    ):
        """
        Initialize Baldwinian GA.

        Args:
            fitness_function: Fitness function
            local_optimizer: Local optimization function
            baldwinian_rate: Probability of applying local optimization
            **ga_params: Additional GA parameters
        """
        super().__init__(fitness_function=fitness_function, **ga_params)
        self.local_optimizer = local_optimizer
        self.baldwinian_rate = baldwinian_rate

    def evolve_generation(self) -> None:
        """Evolve with Baldwinian learning."""
        super().evolve_generation()

        # Apply local optimization but only update fitness
        for i in range(len(self.population.individuals)):
            if np.random.random() < self.baldwinian_rate:
                individual = self.population.individuals[i]
                _, improved_fitness = self.local_optimizer(
                    individual.genome,
                    self.fitness_function
                )

                # Update fitness only (Baldwinian)
                individual.fitness = improved_fitness


class AdaptiveMemetic(MemeticAlgorithm):
    """
    Adaptive Memetic Algorithm that adjusts local search intensity.

    Increases local search when convergence slows, decreases when diverse.
    """

    def __init__(
        self,
        fitness_function: FitnessFunction,
        min_ls_rate: float = 0.05,
        max_ls_rate: float = 0.5,
        **ga_params
    ):
        """
        Initialize Adaptive Memetic Algorithm.

        Args:
            fitness_function: Fitness function
            min_ls_rate: Minimum local search rate
            max_ls_rate: Maximum local search rate
            **ga_params: Additional GA parameters
        """
        super().__init__(
            fitness_function=fitness_function,
            local_search_rate=min_ls_rate,
            **ga_params
        )
        self.min_ls_rate = min_ls_rate
        self.max_ls_rate = max_ls_rate
        self.fitness_history_window = []

    def evolve_generation(self) -> None:
        """Evolve with adaptive local search rate."""
        # Adapt local search rate based on progress
        if len(self.stats['best_fitness']) > 10:
            recent_improvement = (
                self.stats['best_fitness'][-1] - self.stats['best_fitness'][-10]
            )

            if abs(recent_improvement) < self.convergence_threshold:
                # Slow progress, increase local search
                self.local_search_rate = min(
                    self.max_ls_rate,
                    self.local_search_rate * 1.2
                )
            else:
                # Good progress, decrease local search
                self.local_search_rate = max(
                    self.min_ls_rate,
                    self.local_search_rate * 0.9
                )

        # Evolve with current local search rate
        super().evolve_generation()
