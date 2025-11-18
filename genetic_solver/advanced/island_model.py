"""Island Model for parallel genetic algorithms."""

from typing import Callable, List, Optional, Dict, Any
import numpy as np
from joblib import Parallel, delayed
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population
from genetic_solver.core.fitness_function import FitnessFunction
import time


class IslandModel:
    """
    Island Model for parallel genetic algorithms.

    Multiple populations (islands) evolve independently with periodic
    migration of individuals between islands.

    Features:
    - Parallel evolution of multiple islands
    - Periodic migration of best individuals
    - Different selection strategies per island
    - Topology-based migration patterns
    """

    def __init__(
        self,
        num_islands: int = 4,
        migration_interval: int = 10,
        migration_size: int = 2,
        topology: str = "ring",
        n_jobs: int = -1,
    ):
        """
        Initialize the island model.

        Args:
            num_islands: Number of separate islands
            migration_interval: Generations between migrations
            migration_size: Number of individuals to migrate
            topology: Migration topology ('ring', 'star', 'full')
            n_jobs: Number of parallel jobs (-1 for all cores)
        """
        self.num_islands = num_islands
        self.migration_interval = migration_interval
        self.migration_size = migration_size
        self.topology = topology
        self.n_jobs = n_jobs

        self.islands: List[GeneticAlgorithm] = []
        self.best_individual: Optional[Individual] = None
        self.generation = 0

        # Statistics
        self.stats: Dict[str, List[Any]] = {
            'best_fitness_per_island': [[] for _ in range(num_islands)],
            'global_best_fitness': [],
            'diversity_per_island': [[] for _ in range(num_islands)],
        }

    def create_islands(
        self,
        fitness_function: FitnessFunction,
        population_size: int = 100,
        **ga_params
    ) -> None:
        """
        Create and initialize islands.

        Args:
            fitness_function: Fitness function for evaluation
            population_size: Population size per island
            **ga_params: Additional parameters for GeneticAlgorithm
        """
        for i in range(self.num_islands):
            ga = GeneticAlgorithm(
                fitness_function=fitness_function,
                population_size=population_size,
                verbose=False,  # Disable individual island logging
                **ga_params
            )
            self.islands.append(ga)

    def initialize_populations(self, generator: Callable[[], Any]) -> None:
        """
        Initialize populations for all islands.

        Args:
            generator: Function to generate random genomes
        """
        for island in self.islands:
            island.initialize_population(generator)

        # Initialize best individual
        self._update_global_best()

    def set_selection_strategies(self, strategies: List[Callable]) -> None:
        """
        Set different selection strategies for each island.

        Args:
            strategies: List of selection functions (one per island)
        """
        for i, island in enumerate(self.islands):
            strategy_idx = i % len(strategies)
            island.set_selection(strategies[strategy_idx])

    def set_crossover_operators(self, operators: List[Callable]) -> None:
        """
        Set different crossover operators for each island.

        Args:
            operators: List of crossover functions (one per island)
        """
        for i, island in enumerate(self.islands):
            operator_idx = i % len(operators)
            island.set_crossover(operators[operator_idx])

    def set_mutation_operators(self, operators: List[Callable]) -> None:
        """
        Set different mutation operators for each island.

        Args:
            operators: List of mutation functions (one per island)
        """
        for i, island in enumerate(self.islands):
            operator_idx = i % len(operators)
            island.set_mutation(operators[operator_idx])

    def _get_migration_pairs(self) -> List[tuple]:
        """
        Get migration pairs based on topology.

        Returns:
            List of (source_island, target_island) pairs
        """
        pairs = []

        if self.topology == "ring":
            # Each island sends to next island in ring
            for i in range(self.num_islands):
                pairs.append((i, (i + 1) % self.num_islands))

        elif self.topology == "star":
            # All islands exchange with island 0
            for i in range(1, self.num_islands):
                pairs.append((i, 0))
                pairs.append((0, i))

        elif self.topology == "full":
            # All islands exchange with all others
            for i in range(self.num_islands):
                for j in range(self.num_islands):
                    if i != j:
                        pairs.append((i, j))

        return pairs

    def migrate(self) -> None:
        """Perform migration between islands."""
        migration_pairs = self._get_migration_pairs()

        # Collect migrants from each island
        migrants: Dict[int, List[Individual]] = {i: [] for i in range(self.num_islands)}

        for source, target in migration_pairs:
            if source not in migrants:
                continue

            # Get best individuals from source island
            source_pop = self.islands[source].population
            best_individuals = source_pop.get_elite(self.migration_size)

            # Copy migrants
            migrants[target].extend([ind.copy() for ind in best_individuals])

        # Replace worst individuals in each island with migrants
        for island_idx, incoming in migrants.items():
            if not incoming:
                continue

            population = self.islands[island_idx].population

            # Sort by fitness to find worst individuals
            population.sort_by_fitness(reverse=False)

            # Replace worst individuals with migrants
            num_to_replace = min(len(incoming), len(population.individuals))
            for i in range(num_to_replace):
                population.individuals[i] = incoming[i]

    def _update_global_best(self) -> None:
        """Update the global best individual across all islands."""
        for island in self.islands:
            if island.population is not None:
                island_best = island.population.get_best()
                if (self.best_individual is None or
                    island_best.fitness > self.best_individual.fitness):
                    self.best_individual = island_best.copy()

    def _evolve_island(self, island: GeneticAlgorithm) -> GeneticAlgorithm:
        """
        Evolve a single island for one generation.

        Args:
            island: Island to evolve

        Returns:
            Evolved island
        """
        island.evolve_generation()
        return island

    def evolve_generation(self) -> None:
        """Evolve all islands for one generation in parallel."""
        # Parallel evolution
        if self.n_jobs != 1:
            self.islands = Parallel(n_jobs=self.n_jobs)(
                delayed(self._evolve_island)(island)
                for island in self.islands
            )
        else:
            # Sequential evolution
            for i in range(len(self.islands)):
                self.islands[i] = self._evolve_island(self.islands[i])

        self.generation += 1

        # Migration
        if self.generation % self.migration_interval == 0:
            self.migrate()

        # Update global best
        self._update_global_best()

        # Record statistics
        self.stats['global_best_fitness'].append(
            self.best_individual.fitness if self.best_individual else 0.0
        )

        for i, island in enumerate(self.islands):
            if island.population is not None:
                self.stats['best_fitness_per_island'][i].append(
                    island.population.get_best().fitness
                )
                self.stats['diversity_per_island'][i].append(
                    island.population.calculate_diversity()
                )

    def run(self, max_generations: int = 1000, verbose: bool = True) -> Individual:
        """
        Run the island model genetic algorithm.

        Args:
            max_generations: Maximum number of generations
            verbose: Whether to print progress

        Returns:
            Best individual found
        """
        for gen in range(max_generations):
            self.evolve_generation()

            if verbose and gen % 10 == 0:
                print(f"Generation {self.generation}: "
                      f"Global Best={self.best_individual.fitness:.6f}")

                # Show island diversity
                diversities = [
                    island.population.calculate_diversity()
                    for island in self.islands
                ]
                print(f"  Island Diversities: {[f'{d:.4f}' for d in diversities]}")

        if verbose:
            print(f"\nFinal best fitness: {self.best_individual.fitness:.6f}")

        return self.best_individual

    def get_statistics(self) -> Dict[str, Any]:
        """Get island model statistics."""
        return self.stats.copy()

    def get_island_statistics(self, island_idx: int) -> Dict[str, List[Any]]:
        """
        Get statistics for a specific island.

        Args:
            island_idx: Index of the island

        Returns:
            Statistics dictionary for the island
        """
        if island_idx >= self.num_islands:
            raise ValueError(f"Invalid island index: {island_idx}")

        return self.islands[island_idx].get_statistics()
