"""Tournament selection implementation."""

import numpy as np
from typing import Callable
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population


def tournament_selection(
    population: Population,
    tournament_size: int = 3
) -> Callable[[Population], Individual]:
    """
    Create a tournament selection function.

    Tournament selection randomly picks tournament_size individuals
    and returns the best one.

    Args:
        population: Not used in factory, but kept for signature compatibility
        tournament_size: Number of individuals in each tournament

    Returns:
        Selection function that picks an individual via tournament
    """
    def select(pop: Population) -> Individual:
        """
        Select an individual using tournament selection.

        Args:
            pop: Population to select from

        Returns:
            Selected individual
        """
        # Randomly select tournament_size individuals
        tournament_indices = np.random.choice(
            len(pop.individuals),
            size=min(tournament_size, len(pop.individuals)),
            replace=False
        )

        tournament = [pop.individuals[i] for i in tournament_indices]

        # Return the best individual in the tournament
        return max(tournament, key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'))

    return select


def create_tournament_selector(tournament_size: int = 3) -> Callable[[Population], Individual]:
    """
    Create a tournament selection function with specified tournament size.

    Args:
        tournament_size: Number of individuals in each tournament

    Returns:
        Selection function
    """
    def select(population: Population) -> Individual:
        """Select an individual using tournament selection."""
        tournament_indices = np.random.choice(
            len(population.individuals),
            size=min(tournament_size, len(population.individuals)),
            replace=False
        )

        tournament = [population.individuals[i] for i in tournament_indices]
        return max(tournament, key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'))

    return select


def adaptive_tournament_selection(
    population: Population,
    base_size: int = 3,
    diversity_threshold: float = 0.1
) -> Individual:
    """
    Tournament selection with adaptive tournament size.

    Increases tournament size when diversity is high to maintain
    selection pressure, decreases when diversity is low to promote exploration.

    Args:
        population: Population to select from
        base_size: Base tournament size
        diversity_threshold: Diversity threshold for adaptation

    Returns:
        Selected individual
    """
    diversity = population.calculate_diversity()

    # Adapt tournament size based on diversity
    if diversity > diversity_threshold:
        tournament_size = min(base_size + 2, len(population.individuals))
    else:
        tournament_size = max(2, base_size - 1)

    tournament_indices = np.random.choice(
        len(population.individuals),
        size=tournament_size,
        replace=False
    )

    tournament = [population.individuals[i] for i in tournament_indices]
    return max(tournament, key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'))
