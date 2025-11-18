"""Main genetic algorithm orchestrator."""

from typing import Callable, Optional, List, Dict, Any, Tuple
import numpy as np
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population
from genetic_solver.core.fitness_function import FitnessFunction
import time


class GeneticAlgorithm:
    """
    Main genetic algorithm implementation with advanced features.

    Features:
    - Multiple selection strategies
    - Adaptive mutation rates
    - Elitism
    - Convergence detection
    - Statistics tracking
    """

    def __init__(
        self,
        fitness_function: FitnessFunction,
        population_size: int = 100,
        elite_size: int = 10,
        mutation_rate: float = 0.01,
        crossover_rate: float = 0.8,
        max_generations: int = 1000,
        convergence_threshold: float = 1e-6,
        adaptive_mutation: bool = True,
        verbose: bool = True,
    ):
        """
        Initialize the genetic algorithm.

        Args:
            fitness_function: Function to evaluate solution fitness
            population_size: Number of individuals in population
            elite_size: Number of elite individuals to preserve
            mutation_rate: Initial mutation rate
            crossover_rate: Probability of crossover
            max_generations: Maximum number of generations
            convergence_threshold: Fitness change threshold for convergence
            adaptive_mutation: Whether to use adaptive mutation rates
            verbose: Whether to print progress information
        """
        self.fitness_function = fitness_function
        self.population_size = population_size
        self.elite_size = elite_size
        self.mutation_rate = mutation_rate
        self.initial_mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.max_generations = max_generations
        self.convergence_threshold = convergence_threshold
        self.adaptive_mutation = adaptive_mutation
        self.verbose = verbose

        self.population: Optional[Population] = None
        self.best_individual: Optional[Individual] = None
        self.generation = 0

        # Statistics tracking
        self.stats: Dict[str, List[Any]] = {
            'best_fitness': [],
            'avg_fitness': [],
            'diversity': [],
            'mutation_rate': [],
            'generation_time': [],
        }

        # Selection, crossover, and mutation functions (to be set)
        self.selection_func: Optional[Callable] = None
        self.crossover_func: Optional[Callable] = None
        self.mutation_func: Optional[Callable] = None

    def initialize_population(self, generator: Callable[[], Any]) -> None:
        """
        Initialize the population with random individuals.

        Args:
            generator: Function that generates a random genome
        """
        individuals = []
        for _ in range(self.population_size):
            genome = generator()
            individual = Individual(genome)
            individuals.append(individual)

        self.population = Population(individuals, self.population_size)
        self.population.evaluate_fitness(self.fitness_function)
        self.best_individual = self.population.get_best()

    def set_selection(self, selection_func: Callable) -> None:
        """Set the selection function."""
        self.selection_func = selection_func

    def set_crossover(self, crossover_func: Callable) -> None:
        """Set the crossover function."""
        self.crossover_func = crossover_func

    def set_mutation(self, mutation_func: Callable) -> None:
        """Set the mutation function."""
        self.mutation_func = mutation_func

    def adapt_mutation_rate(self) -> None:
        """Adjust mutation rate based on population diversity."""
        if not self.adaptive_mutation or self.population is None:
            return

        diversity = self.population.calculate_diversity()
        fitness_std = self.population.get_fitness_std()

        # Increase mutation when diversity is low
        if diversity < 0.1 or fitness_std < self.convergence_threshold:
            self.mutation_rate = min(0.5, self.mutation_rate * 1.1)
        else:
            # Gradually decrease mutation rate
            self.mutation_rate = max(self.initial_mutation_rate, self.mutation_rate * 0.95)

    def check_convergence(self) -> bool:
        """
        Check if the algorithm has converged.

        Returns:
            True if converged, False otherwise
        """
        if len(self.stats['best_fitness']) < 10:
            return False

        recent_fitness = self.stats['best_fitness'][-10:]
        fitness_change = max(recent_fitness) - min(recent_fitness)

        return fitness_change < self.convergence_threshold

    def evolve_generation(self) -> None:
        """Evolve one generation."""
        if self.population is None:
            raise ValueError("Population not initialized")

        if self.selection_func is None or self.crossover_func is None or self.mutation_func is None:
            raise ValueError("Selection, crossover, or mutation function not set")

        start_time = time.time()

        # Get elite individuals
        elite = self.population.get_elite(self.elite_size)

        # Create new population
        new_individuals = [ind.copy() for ind in elite]

        # Generate offspring
        while len(new_individuals) < self.population_size:
            # Selection
            parent1 = self.selection_func(self.population)
            parent2 = self.selection_func(self.population)

            # Crossover
            if np.random.random() < self.crossover_rate:
                child1_genome, child2_genome = self.crossover_func(
                    parent1.genome, parent2.genome
                )
            else:
                child1_genome = parent1.genome
                child2_genome = parent2.genome

            # Mutation
            child1_genome = self.mutation_func(child1_genome, self.mutation_rate)
            if len(new_individuals) + 1 < self.population_size:
                child2_genome = self.mutation_func(child2_genome, self.mutation_rate)

            new_individuals.append(Individual(child1_genome))
            if len(new_individuals) < self.population_size:
                new_individuals.append(Individual(child2_genome))

        # Update population
        self.population.individuals = new_individuals[:self.population_size]
        self.population.evaluate_fitness(self.fitness_function)
        self.population.generation += 1
        self.generation = self.population.generation

        # Update best individual
        current_best = self.population.get_best()
        if self.best_individual is None or current_best.fitness > self.best_individual.fitness:
            self.best_individual = current_best.copy()

        # Adapt mutation rate
        self.adapt_mutation_rate()

        # Record statistics
        self.population.record_statistics()
        self.stats['best_fitness'].append(self.best_individual.fitness)
        self.stats['avg_fitness'].append(self.population.get_average_fitness())
        self.stats['diversity'].append(self.population.calculate_diversity())
        self.stats['mutation_rate'].append(self.mutation_rate)
        self.stats['generation_time'].append(time.time() - start_time)

        if self.verbose and self.generation % 10 == 0:
            print(f"Generation {self.generation}: "
                  f"Best={self.best_individual.fitness:.6f}, "
                  f"Avg={self.population.get_average_fitness():.6f}, "
                  f"Diversity={self.population.calculate_diversity():.6f}")

    def run(self) -> Individual:
        """
        Run the genetic algorithm.

        Returns:
            The best individual found
        """
        if self.population is None:
            raise ValueError("Population not initialized")

        for gen in range(self.max_generations):
            self.evolve_generation()

            if self.check_convergence():
                if self.verbose:
                    print(f"Converged at generation {self.generation}")
                break

        if self.verbose:
            print(f"\nFinal best fitness: {self.best_individual.fitness:.6f}")
            print(f"Total evaluations: {self.fitness_function.get_evaluation_count()}")

        return self.best_individual

    def get_statistics(self) -> Dict[str, List[Any]]:
        """Get algorithm statistics."""
        return self.stats.copy()
