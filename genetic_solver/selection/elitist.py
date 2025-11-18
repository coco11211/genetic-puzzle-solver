"""Elitist selection strategies."""

from typing import List
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population


def elitist_selection(
    population: Population,
    elite_size: int
) -> List[Individual]:
    """
    Select the top elite_size individuals.

    Args:
        population: Population to select from
        elite_size: Number of elite individuals to select

    Returns:
        List of elite individuals
    """
    return population.get_elite(elite_size)


def age_based_elitism(
    population: Population,
    elite_size: int,
    max_age: int = 10
) -> List[Individual]:
    """
    Elitist selection with age limit.

    Prevents elite individuals from dominating for too many generations.

    Args:
        population: Population to select from
        elite_size: Number of elite individuals to select
        max_age: Maximum age for elite individuals

    Returns:
        List of elite individuals under age limit
    """
    # Filter by age
    eligible = [ind for ind in population.individuals if ind.age < max_age]

    if not eligible:
        # If all are too old, reset ages and select normally
        for ind in population.individuals:
            ind.age = 0
        eligible = population.individuals

    # Sort by fitness
    eligible.sort(key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'), reverse=True)

    return eligible[:elite_size]


def diversity_preserving_elitism(
    population: Population,
    elite_size: int,
    diversity_threshold: float = 0.1
) -> List[Individual]:
    """
    Elitist selection that maintains diversity.

    Selects elite individuals that are sufficiently different from each other.

    Args:
        population: Population to select from
        elite_size: Target number of elite individuals
        diversity_threshold: Minimum diversity between elite individuals

    Returns:
        List of diverse elite individuals
    """
    # Sort by fitness
    sorted_individuals = sorted(
        population.individuals,
        key=lambda ind: ind.fitness if ind.fitness is not None else float('-inf'),
        reverse=True
    )

    elite = [sorted_individuals[0]]  # Always include the best

    for individual in sorted_individuals[1:]:
        if len(elite) >= elite_size:
            break

        # Check diversity with existing elite
        diverse_enough = True
        for elite_ind in elite:
            try:
                # Calculate similarity (simple Euclidean distance)
                genome1 = individual.get_genome_array()
                genome2 = elite_ind.get_genome_array()
                distance = ((genome1 - genome2) ** 2).mean() ** 0.5

                if distance < diversity_threshold:
                    diverse_enough = False
                    break
            except:
                # If comparison fails, assume diverse
                pass

        if diverse_enough:
            elite.append(individual)

    # Fill up to elite_size if needed
    if len(elite) < elite_size:
        for individual in sorted_individuals:
            if individual not in elite:
                elite.append(individual)
                if len(elite) >= elite_size:
                    break

    return elite[:elite_size]
