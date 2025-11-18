"""Rank-based selection implementation."""

import numpy as np
from typing import Callable
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population


def rank_based_selection(
    population: Population,
    selection_pressure: float = 1.5
) -> Individual:
    """
    Rank-based selection.

    Individuals are selected based on their rank (position) rather than
    raw fitness values. This helps when fitness values have large variance.

    Args:
        population: Population to select from
        selection_pressure: Controls selection pressure (1.0-2.0 recommended)

    Returns:
        Selected individual
    """
    # Sort population by fitness
    sorted_individuals = sorted(
        population.individuals,
        key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf')
    )

    n = len(sorted_individuals)

    # Calculate rank-based probabilities using linear ranking
    # P(i) = (2 - s)/n + (2*i*(s-1))/(n*(n-1))
    # where s is selection_pressure and i is rank (0-indexed)

    probabilities = []
    for i in range(n):
        prob = (2 - selection_pressure) / n + (2 * i * (selection_pressure - 1)) / (n * (n - 1))
        probabilities.append(prob)

    probabilities = np.array(probabilities)
    probabilities = probabilities / np.sum(probabilities)  # Normalize

    # Select individual
    selected_index = np.random.choice(n, p=probabilities)
    return sorted_individuals[selected_index]


def create_rank_selector(selection_pressure: float = 1.5) -> Callable[[Population], Individual]:
    """
    Create a rank-based selection function.

    Args:
        selection_pressure: Controls selection pressure (1.0-2.0)

    Returns:
        Selection function
    """
    def select(population: Population) -> Individual:
        """Select an individual using rank-based selection."""
        return rank_based_selection(population, selection_pressure)

    return select


def exponential_rank_selection(
    population: Population,
    base: float = 0.95
) -> Individual:
    """
    Exponential rank-based selection.

    Uses exponential distribution for rank probabilities.
    Higher ranks get exponentially higher selection probability.

    Args:
        population: Population to select from
        base: Base for exponential (0 < base < 1)

    Returns:
        Selected individual
    """
    # Sort population by fitness
    sorted_individuals = sorted(
        population.individuals,
        key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf')
    )

    n = len(sorted_individuals)

    # Calculate exponential probabilities
    probabilities = np.array([base ** (n - i - 1) for i in range(n)])
    probabilities = probabilities / np.sum(probabilities)

    # Select individual
    selected_index = np.random.choice(n, p=probabilities)
    return sorted_individuals[selected_index]


def truncation_selection(
    population: Population,
    truncation_rate: float = 0.5
) -> Individual:
    """
    Truncation selection.

    Only the top truncation_rate proportion of individuals are eligible
    for selection, chosen uniformly.

    Args:
        population: Population to select from
        truncation_rate: Proportion of top individuals to consider (0-1)

    Returns:
        Selected individual
    """
    # Sort population by fitness
    sorted_individuals = sorted(
        population.individuals,
        key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'),
        reverse=True
    )

    # Calculate truncation threshold
    truncation_size = max(1, int(len(sorted_individuals) * truncation_rate))

    # Select uniformly from top individuals
    selected_index = np.random.randint(0, truncation_size)
    return sorted_individuals[selected_index]
