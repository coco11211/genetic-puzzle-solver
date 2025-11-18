"""NSGA-II: Non-dominated Sorting Genetic Algorithm II."""

from typing import Callable, List, Optional, Dict, Any, Tuple
import numpy as np
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population
from genetic_solver.core.fitness_function import MultiObjectiveFitness
import time


class NSGAII:
    """
    NSGA-II for multi-objective optimization.

    Features:
    - Fast non-dominated sorting
    - Crowding distance calculation
    - Elite-preserving selection
    - Multi-objective fitness evaluation
    """

    def __init__(
        self,
        fitness_function: MultiObjectiveFitness,
        population_size: int = 100,
        crossover_rate: float = 0.9,
        mutation_rate: float = 0.1,
        max_generations: int = 1000,
        verbose: bool = True,
    ):
        """
        Initialize NSGA-II.

        Args:
            fitness_function: Multi-objective fitness function
            population_size: Population size (must be even)
            crossover_rate: Probability of crossover
            mutation_rate: Probability of mutation
            max_generations: Maximum number of generations
            verbose: Whether to print progress
        """
        if population_size % 2 != 0:
            population_size += 1  # Ensure even population size

        self.fitness_function = fitness_function
        self.population_size = population_size
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.max_generations = max_generations
        self.verbose = verbose

        self.population: Optional[Population] = None
        self.pareto_fronts: List[List[Individual]] = []
        self.generation = 0

        # Operators (to be set)
        self.crossover_func: Optional[Callable] = None
        self.mutation_func: Optional[Callable] = None

        # Statistics
        self.stats: Dict[str, List[Any]] = {
            'hypervolume': [],
            'spread': [],
            'num_pareto_solutions': [],
        }

    def initialize_population(self, generator: Callable[[], Any]) -> None:
        """
        Initialize the population.

        Args:
            generator: Function to generate random genomes
        """
        individuals = []
        for _ in range(self.population_size):
            genome = generator()
            individual = Individual(genome)
            individuals.append(individual)

        self.population = Population(individuals, self.population_size)
        self._evaluate_population(self.population.individuals)

    def set_crossover(self, crossover_func: Callable) -> None:
        """Set the crossover function."""
        self.crossover_func = crossover_func

    def set_mutation(self, mutation_func: Callable) -> None:
        """Set the mutation function."""
        self.mutation_func = mutation_func

    def _evaluate_population(self, individuals: List[Individual]) -> None:
        """
        Evaluate objectives for all individuals.

        Args:
            individuals: List of individuals to evaluate
        """
        for individual in individuals:
            individual.objectives = self.fitness_function.evaluate_objectives(
                individual.genome
            )
            # Also set single fitness value
            individual.fitness = sum(individual.objectives) / len(individual.objectives)

    def _fast_non_dominated_sort(
        self,
        individuals: List[Individual]
    ) -> List[List[Individual]]:
        """
        Fast non-dominated sorting algorithm.

        Args:
            individuals: List of individuals to sort

        Returns:
            List of Pareto fronts (each front is a list of individuals)
        """
        # Reset domination info
        for individual in individuals:
            individual.domination_count = 0
            individual.dominated_solutions = []

        # Calculate domination
        fronts: List[List[Individual]] = [[]]

        for i, individual_i in enumerate(individuals):
            for j, individual_j in enumerate(individuals):
                if i == j:
                    continue

                if individual_i.dominates(individual_j):
                    individual_i.dominated_solutions.append(individual_j)
                elif individual_j.dominates(individual_i):
                    individual_i.domination_count += 1

            if individual_i.domination_count == 0:
                individual_i.rank = 0
                fronts[0].append(individual_i)

        # Build subsequent fronts
        current_front = 0
        while fronts[current_front]:
            next_front = []
            for individual in fronts[current_front]:
                for dominated in individual.dominated_solutions:
                    dominated.domination_count -= 1
                    if dominated.domination_count == 0:
                        dominated.rank = current_front + 1
                        next_front.append(dominated)

            current_front += 1
            if next_front:
                fronts.append(next_front)
            else:
                break

        return fronts

    def _calculate_crowding_distance(self, front: List[Individual]) -> None:
        """
        Calculate crowding distance for individuals in a front.

        Args:
            front: List of individuals in the same front
        """
        if not front:
            return

        num_objectives = len(front[0].objectives)

        # Initialize crowding distance
        for individual in front:
            individual.crowding_distance = 0.0

        # Calculate for each objective
        for m in range(num_objectives):
            # Sort by objective m
            front.sort(key=lambda ind: ind.objectives[m])

            # Set boundary points to infinity
            front[0].crowding_distance = float('inf')
            front[-1].crowding_distance = float('inf')

            # Calculate crowding distance
            obj_min = front[0].objectives[m]
            obj_max = front[-1].objectives[m]
            obj_range = obj_max - obj_min

            if obj_range == 0:
                continue

            for i in range(1, len(front) - 1):
                front[i].crowding_distance += (
                    (front[i + 1].objectives[m] - front[i - 1].objectives[m]) / obj_range
                )

    def _crowded_comparison(self, ind1: Individual, ind2: Individual) -> bool:
        """
        Crowded comparison operator.

        Returns True if ind1 is better than ind2.

        Args:
            ind1: First individual
            ind2: Second individual

        Returns:
            True if ind1 should be preferred over ind2
        """
        if ind1.rank < ind2.rank:
            return True
        elif ind1.rank == ind2.rank:
            return ind1.crowding_distance > ind2.crowding_distance
        return False

    def _tournament_selection(self, population: List[Individual]) -> Individual:
        """
        Binary tournament selection based on crowded comparison.

        Args:
            population: Population to select from

        Returns:
            Selected individual
        """
        idx1, idx2 = np.random.choice(len(population), size=2, replace=False)
        ind1, ind2 = population[idx1], population[idx2]

        if self._crowded_comparison(ind1, ind2):
            return ind1
        return ind2

    def evolve_generation(self) -> None:
        """Evolve one generation using NSGA-II."""
        if self.population is None:
            raise ValueError("Population not initialized")

        # Create offspring population
        offspring = []

        while len(offspring) < self.population_size:
            # Selection
            parent1 = self._tournament_selection(self.population.individuals)
            parent2 = self._tournament_selection(self.population.individuals)

            # Crossover
            if np.random.random() < self.crossover_rate and self.crossover_func:
                child1_genome, child2_genome = self.crossover_func(
                    parent1.genome, parent2.genome
                )
            else:
                child1_genome = parent1.genome
                child2_genome = parent2.genome

            # Mutation
            if self.mutation_func:
                child1_genome = self.mutation_func(child1_genome, self.mutation_rate)
                if len(offspring) + 1 < self.population_size:
                    child2_genome = self.mutation_func(child2_genome, self.mutation_rate)

            offspring.append(Individual(child1_genome))
            if len(offspring) < self.population_size:
                offspring.append(Individual(child2_genome))

        # Evaluate offspring
        self._evaluate_population(offspring)

        # Combine parent and offspring populations
        combined = self.population.individuals + offspring

        # Fast non-dominated sorting
        fronts = self._fast_non_dominated_sort(combined)
        self.pareto_fronts = fronts

        # Create new population
        new_population = []
        for front in fronts:
            if len(new_population) + len(front) <= self.population_size:
                # Calculate crowding distance
                self._calculate_crowding_distance(front)
                new_population.extend(front)
            else:
                # Calculate crowding distance and sort
                self._calculate_crowding_distance(front)
                front.sort(key=lambda ind: ind.crowding_distance, reverse=True)

                # Fill remaining slots
                remaining = self.population_size - len(new_population)
                new_population.extend(front[:remaining])
                break

        self.population.individuals = new_population
        self.population.generation += 1
        self.generation = self.population.generation

        # Record statistics
        self._record_statistics()

        if self.verbose and self.generation % 10 == 0:
            print(f"Generation {self.generation}: "
                  f"Pareto solutions={len(self.pareto_fronts[0])}")

    def _record_statistics(self) -> None:
        """Record current generation statistics."""
        if self.pareto_fronts:
            self.stats['num_pareto_solutions'].append(len(self.pareto_fronts[0]))

            # Calculate spread metric
            spread = self._calculate_spread(self.pareto_fronts[0])
            self.stats['spread'].append(spread)

    def _calculate_spread(self, pareto_front: List[Individual]) -> float:
        """
        Calculate spread metric for Pareto front.

        Args:
            pareto_front: First Pareto front

        Returns:
            Spread value (lower is better)
        """
        if len(pareto_front) < 2:
            return 0.0

        num_objectives = len(pareto_front[0].objectives)
        distances = []

        for m in range(num_objectives):
            # Sort by objective
            sorted_front = sorted(pareto_front, key=lambda ind: ind.objectives[m])

            # Calculate distances
            for i in range(len(sorted_front) - 1):
                dist = sorted_front[i + 1].objectives[m] - sorted_front[i].objectives[m]
                distances.append(dist)

        if not distances:
            return 0.0

        mean_dist = np.mean(distances)
        spread = np.std(distances) / (mean_dist + 1e-10)

        return float(spread)

    def run(self) -> List[Individual]:
        """
        Run NSGA-II.

        Returns:
            Pareto front (list of non-dominated individuals)
        """
        if self.population is None:
            raise ValueError("Population not initialized")

        for gen in range(self.max_generations):
            self.evolve_generation()

        if self.verbose:
            print(f"\nFinal Pareto front size: {len(self.pareto_fronts[0])}")

        return self.pareto_fronts[0]

    def get_pareto_front(self) -> List[Individual]:
        """Get the current Pareto front."""
        if self.pareto_fronts:
            return self.pareto_fronts[0]
        return []

    def get_statistics(self) -> Dict[str, List[Any]]:
        """Get NSGA-II statistics."""
        return self.stats.copy()
