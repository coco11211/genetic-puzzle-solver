"""Mutation operations for genetic algorithms."""

import numpy as np
from typing import Any, List
from copy import deepcopy


def bit_flip_mutation(genome: Any, mutation_rate: float = 0.01) -> Any:
    """
    Bit flip mutation for binary or integer genomes.

    Each gene has mutation_rate probability of being flipped/changed.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of mutation for each gene

    Returns:
        Mutated genome
    """
    mutated = np.array(genome) if not isinstance(genome, np.ndarray) else genome.copy()

    for i in range(len(mutated)):
        if np.random.random() < mutation_rate:
            # For binary, flip; for others, randomize
            if isinstance(mutated[i], (bool, np.bool_)):
                mutated[i] = not mutated[i]
            elif isinstance(mutated[i], (int, np.integer)):
                # Random change for integers
                mutated[i] = np.random.randint(0, 10)  # Assuming 0-9 range
            else:
                # For floats, add small random change
                mutated[i] += np.random.randn() * 0.1

    if isinstance(genome, list):
        return mutated.tolist()
    return mutated


def swap_mutation(genome: List, mutation_rate: float = 0.1) -> List:
    """
    Swap mutation for permutation-based problems.

    Randomly swaps two elements in the genome.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of performing a swap

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    if np.random.random() < mutation_rate:
        # Select two random positions
        idx1, idx2 = np.random.choice(len(mutated), size=2, replace=False)
        # Swap
        mutated[idx1], mutated[idx2] = mutated[idx2], mutated[idx1]

    return mutated


def scramble_mutation(genome: List, mutation_rate: float = 0.1) -> List:
    """
    Scramble mutation for permutation problems.

    Randomly shuffles a subset of genes.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of performing scramble

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    if np.random.random() < mutation_rate:
        # Select a random segment
        size = len(mutated)
        start = np.random.randint(0, size - 1)
        end = np.random.randint(start + 1, size)

        # Scramble the segment
        segment = mutated[start:end]
        np.random.shuffle(segment)
        mutated[start:end] = segment

    return mutated


def inversion_mutation(genome: List, mutation_rate: float = 0.1) -> List:
    """
    Inversion mutation for permutation problems.

    Reverses a random subset of genes.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of performing inversion

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    if np.random.random() < mutation_rate:
        # Select a random segment
        size = len(mutated)
        start = np.random.randint(0, size - 1)
        end = np.random.randint(start + 1, size + 1)

        # Reverse the segment
        mutated[start:end] = mutated[start:end][::-1]

    return mutated


def gaussian_mutation(
    genome: np.ndarray,
    mutation_rate: float = 0.1,
    sigma: float = 0.1
) -> np.ndarray:
    """
    Gaussian mutation for real-valued genomes.

    Adds Gaussian noise to genes.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of mutation for each gene
        sigma: Standard deviation of Gaussian noise

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    for i in range(len(mutated)):
        if np.random.random() < mutation_rate:
            mutated[i] += np.random.normal(0, sigma)

    return mutated


def polynomial_mutation(
    genome: np.ndarray,
    mutation_rate: float = 0.1,
    eta: float = 20.0,
    lower_bound: float = 0.0,
    upper_bound: float = 1.0
) -> np.ndarray:
    """
    Polynomial mutation for real-valued optimization.

    Used in NSGA-II and other modern algorithms.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of mutation for each gene
        eta: Distribution index
        lower_bound: Lower bound for gene values
        upper_bound: Upper bound for gene values

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    for i in range(len(mutated)):
        if np.random.random() < mutation_rate:
            y = mutated[i]
            delta1 = (y - lower_bound) / (upper_bound - lower_bound)
            delta2 = (upper_bound - y) / (upper_bound - lower_bound)

            rand = np.random.random()
            mut_pow = 1.0 / (eta + 1.0)

            if rand < 0.5:
                xy = 1.0 - delta1
                val = 2.0 * rand + (1.0 - 2.0 * rand) * (xy ** (eta + 1.0))
                deltaq = val ** mut_pow - 1.0
            else:
                xy = 1.0 - delta2
                val = 2.0 * (1.0 - rand) + 2.0 * (rand - 0.5) * (xy ** (eta + 1.0))
                deltaq = 1.0 - val ** mut_pow

            y = y + deltaq * (upper_bound - lower_bound)
            mutated[i] = np.clip(y, lower_bound, upper_bound)

    return mutated


def adaptive_mutation(
    genome: Any,
    mutation_rate: float,
    generation: int,
    max_generations: int,
    diversity: float = 0.5
) -> Any:
    """
    Adaptive mutation that adjusts based on generation and diversity.

    Args:
        genome: Genome to mutate
        mutation_rate: Base mutation rate
        generation: Current generation number
        max_generations: Total number of generations
        diversity: Population diversity measure (0-1)

    Returns:
        Mutated genome
    """
    # Adjust mutation rate based on progress and diversity
    progress = generation / max_generations
    adapted_rate = mutation_rate * (1 + (1 - diversity) * (1 - progress))

    # Apply appropriate mutation based on genome type
    if isinstance(genome, list):
        return swap_mutation(genome, adapted_rate)
    else:
        return bit_flip_mutation(genome, adapted_rate)


def creep_mutation(
    genome: np.ndarray,
    mutation_rate: float = 0.1,
    creep_rate: float = 0.05
) -> np.ndarray:
    """
    Creep mutation for real-valued genomes.

    Makes small incremental changes (creep).

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of mutation for each gene
        creep_rate: Maximum proportion of change

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    for i in range(len(mutated)):
        if np.random.random() < mutation_rate:
            # Random creep up or down
            change = mutated[i] * creep_rate * (2 * np.random.random() - 1)
            mutated[i] += change

    return mutated


def uniform_mutation(
    genome: np.ndarray,
    mutation_rate: float = 0.1,
    lower_bound: float = 0.0,
    upper_bound: float = 1.0
) -> np.ndarray:
    """
    Uniform mutation for real-valued genomes.

    Replaces gene with random value from uniform distribution.

    Args:
        genome: Genome to mutate
        mutation_rate: Probability of mutation for each gene
        lower_bound: Lower bound for gene values
        upper_bound: Upper bound for gene values

    Returns:
        Mutated genome
    """
    mutated = genome.copy()

    for i in range(len(mutated)):
        if np.random.random() < mutation_rate:
            mutated[i] = np.random.uniform(lower_bound, upper_bound)

    return mutated
