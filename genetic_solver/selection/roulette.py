"""Roulette wheel selection implementation."""

import numpy as np
from typing import Callable
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population


def roulette_wheel_selection(population: Population) -> Individual:
    """
    Roulette wheel (fitness proportionate) selection.

    Individuals are selected with probability proportional to their fitness.

    Args:
        population: Population to select from

    Returns:
        Selected individual
    """
    # Get fitness values
    fitness_values = np.array([
        ind.fitness if ind.fitness is not None else 0.0
        for ind in population.individuals
    ])

    # Handle negative fitness values by shifting
    min_fitness = np.min(fitness_values)
    if min_fitness < 0:
        fitness_values = fitness_values - min_fitness + 1e-10

    # Add small constant to avoid division by zero
    fitness_values = fitness_values + 1e-10

    # Calculate selection probabilities
    total_fitness = np.sum(fitness_values)
    probabilities = fitness_values / total_fitness

    # Select individual based on probabilities
    selected_index = np.random.choice(len(population.individuals), p=probabilities)
    return population.individuals[selected_index]


def stochastic_universal_sampling(
    population: Population,
    num_selections: int
) -> list[Individual]:
    """
    Stochastic Universal Sampling (SUS).

    A variation of roulette wheel that provides lower variance.
    Makes multiple selections with evenly spaced pointers.

    Args:
        population: Population to select from
        num_selections: Number of individuals to select

    Returns:
        List of selected individuals
    """
    # Get fitness values
    fitness_values = np.array([
        ind.fitness if ind.fitness is not None else 0.0
        for ind in population.individuals
    ])

    # Handle negative fitness values
    min_fitness = np.min(fitness_values)
    if min_fitness < 0:
        fitness_values = fitness_values - min_fitness + 1e-10

    fitness_values = fitness_values + 1e-10
    total_fitness = np.sum(fitness_values)

    # Calculate pointer distance
    pointer_distance = total_fitness / num_selections
    start = np.random.uniform(0, pointer_distance)

    # Generate pointers
    pointers = [start + i * pointer_distance for i in range(num_selections)]

    # Select individuals
    selected = []
    cumulative_fitness = 0
    current_individual = 0

    for pointer in pointers:
        while cumulative_fitness < pointer:
            cumulative_fitness += fitness_values[current_individual]
            current_individual += 1
            if current_individual >= len(population.individuals):
                current_individual = len(population.individuals) - 1
                break

        selected.append(population.individuals[current_individual - 1])

    return selected


def create_roulette_selector() -> Callable[[Population], Individual]:
    """
    Create a roulette wheel selection function.

    Returns:
        Selection function
    """
    def select(population: Population) -> Individual:
        """Select an individual using roulette wheel selection."""
        return roulette_wheel_selection(population)

    return select


def scaled_roulette_selection(
    population: Population,
    scaling_factor: float = 2.0
) -> Individual:
    """
    Roulette wheel selection with fitness scaling.

    Applies linear scaling to fitness values to control selection pressure.

    Args:
        population: Population to select from
        scaling_factor: Factor to scale fitness values

    Returns:
        Selected individual
    """
    # Get fitness values
    fitness_values = np.array([
        ind.fitness if ind.fitness is not None else 0.0
        for ind in population.individuals
    ])

    # Apply linear scaling
    avg_fitness = np.mean(fitness_values)
    max_fitness = np.max(fitness_values)
    min_fitness = np.min(fitness_values)

    if max_fitness > avg_fitness:
        # Scale fitness values
        a = (scaling_factor - 1.0) * avg_fitness / (max_fitness - avg_fitness)
        b = avg_fitness * (max_fitness - scaling_factor * avg_fitness) / (max_fitness - avg_fitness)
        scaled_fitness = a * fitness_values + b
    else:
        scaled_fitness = fitness_values.copy()

    # Ensure non-negative
    scaled_fitness = np.maximum(scaled_fitness, 1e-10)

    # Select using scaled fitness
    total_fitness = np.sum(scaled_fitness)
    probabilities = scaled_fitness / total_fitness

    selected_index = np.random.choice(len(population.individuals), p=probabilities)
    return population.individuals[selected_index]
