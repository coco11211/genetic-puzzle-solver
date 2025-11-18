"""Crossover operations for genetic algorithms."""

import numpy as np
from typing import Tuple, Any, List
from copy import deepcopy


def single_point_crossover(parent1: Any, parent2: Any) -> Tuple[Any, Any]:
    """
    Single-point crossover.

    Selects a random point and swaps the tails of the two parents.

    Args:
        parent1: First parent genome
        parent2: Second parent genome

    Returns:
        Tuple of two offspring genomes
    """
    # Convert to arrays if needed
    p1 = np.array(parent1) if not isinstance(parent1, np.ndarray) else parent1.copy()
    p2 = np.array(parent2) if not isinstance(parent2, np.ndarray) else parent2.copy()

    # Select crossover point
    point = np.random.randint(1, len(p1))

    # Create offspring
    child1 = np.concatenate([p1[:point], p2[point:]])
    child2 = np.concatenate([p2[:point], p1[point:]])

    # Return in same type as input
    if isinstance(parent1, list):
        return child1.tolist(), child2.tolist()
    return child1, child2


def two_point_crossover(parent1: Any, parent2: Any) -> Tuple[Any, Any]:
    """
    Two-point crossover.

    Selects two random points and swaps the middle section.

    Args:
        parent1: First parent genome
        parent2: Second parent genome

    Returns:
        Tuple of two offspring genomes
    """
    p1 = np.array(parent1) if not isinstance(parent1, np.ndarray) else parent1.copy()
    p2 = np.array(parent2) if not isinstance(parent2, np.ndarray) else parent2.copy()

    # Select two crossover points
    points = sorted(np.random.choice(range(1, len(p1)), size=2, replace=False))
    point1, point2 = points[0], points[1]

    # Create offspring
    child1 = np.concatenate([p1[:point1], p2[point1:point2], p1[point2:]])
    child2 = np.concatenate([p2[:point1], p1[point1:point2], p2[point2:]])

    if isinstance(parent1, list):
        return child1.tolist(), child2.tolist()
    return child1, child2


def uniform_crossover(parent1: Any, parent2: Any, prob: float = 0.5) -> Tuple[Any, Any]:
    """
    Uniform crossover.

    Each gene is independently chosen from either parent with given probability.

    Args:
        parent1: First parent genome
        parent2: Second parent genome
        prob: Probability of selecting from parent1 for each gene

    Returns:
        Tuple of two offspring genomes
    """
    p1 = np.array(parent1) if not isinstance(parent1, np.ndarray) else parent1.copy()
    p2 = np.array(parent2) if not isinstance(parent2, np.ndarray) else parent2.copy()

    # Create random mask
    mask = np.random.random(len(p1)) < prob

    # Create offspring
    child1 = np.where(mask, p1, p2)
    child2 = np.where(mask, p2, p1)

    if isinstance(parent1, list):
        return child1.tolist(), child2.tolist()
    return child1, child2


def order_crossover(parent1: List, parent2: List) -> Tuple[List, List]:
    """
    Order crossover (OX) for permutation-based problems.

    Preserves the relative order of elements from parents.
    Commonly used for TSP and other permutation problems.

    Args:
        parent1: First parent genome (must be a permutation)
        parent2: Second parent genome (must be a permutation)

    Returns:
        Tuple of two offspring genomes
    """
    size = len(parent1)
    child1 = [None] * size
    child2 = [None] * size

    # Select two crossover points
    points = sorted(np.random.choice(range(size), size=2, replace=False))
    start, end = points[0], points[1]

    # Copy segment from parent1 to child1
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]

    # Fill remaining positions preserving order from other parent
    def fill_child(child, parent, other_parent):
        current_pos = end
        for i in range(size):
            pos = (end + i) % size
            if other_parent[pos] not in child:
                while child[current_pos % size] is not None:
                    current_pos += 1
                child[current_pos % size] = other_parent[pos]

    fill_child(child1, parent1, parent2)
    fill_child(child2, parent2, parent1)

    return child1, child2


def cycle_crossover(parent1: List, parent2: List) -> Tuple[List, List]:
    """
    Cycle crossover (CX) for permutation-based problems.

    Creates offspring by identifying cycles in the parent genomes.

    Args:
        parent1: First parent genome
        parent2: Second parent genome

    Returns:
        Tuple of two offspring genomes
    """
    size = len(parent1)
    child1 = [None] * size
    child2 = [None] * size

    # Find cycles
    cycle_num = 0
    while None in child1:
        # Find start of new cycle
        index = child1.index(None)
        cycle_num += 1

        # Trace the cycle
        while child1[index] is None:
            if cycle_num % 2 == 1:
                child1[index] = parent1[index]
                child2[index] = parent2[index]
            else:
                child1[index] = parent2[index]
                child2[index] = parent1[index]

            # Find next index in cycle
            value = parent2[index]
            index = parent1.index(value)

    return child1, child2


def pmx_crossover(parent1: List, parent2: List) -> Tuple[List, List]:
    """
    Partially Mapped Crossover (PMX) for permutation problems.

    Exchanges a segment and repairs conflicts.

    Args:
        parent1: First parent genome
        parent2: Second parent genome

    Returns:
        Tuple of two offspring genomes
    """
    size = len(parent1)
    child1 = [-1] * size
    child2 = [-1] * size

    # Select crossover points
    points = sorted(np.random.choice(range(size), size=2, replace=False))
    start, end = points[0], points[1]

    # Copy segments
    child1[start:end] = parent1[start:end]
    child2[start:end] = parent2[start:end]

    # Create mapping
    def fill_pmx(child, p1, p2):
        for i in range(size):
            if i < start or i >= end:
                candidate = p2[i]
                while candidate in child[start:end]:
                    # Find mapping
                    idx = p2[start:end].index(candidate)
                    candidate = p1[start + idx]
                child[i] = candidate

    fill_pmx(child1, parent1, parent2)
    fill_pmx(child2, parent2, parent1)

    return child1, child2


def arithmetic_crossover(
    parent1: np.ndarray,
    parent2: np.ndarray,
    alpha: float = 0.5
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Arithmetic crossover for real-valued genomes.

    Creates offspring as weighted averages of parents.

    Args:
        parent1: First parent genome
        parent2: Second parent genome
        alpha: Weight for parent1 (0-1)

    Returns:
        Tuple of two offspring genomes
    """
    child1 = alpha * parent1 + (1 - alpha) * parent2
    child2 = (1 - alpha) * parent1 + alpha * parent2

    return child1, child2


def simulated_binary_crossover(
    parent1: np.ndarray,
    parent2: np.ndarray,
    eta: float = 20.0
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Simulated Binary Crossover (SBX) for real-valued optimization.

    Mimics the behavior of single-point crossover for binary strings.

    Args:
        parent1: First parent genome
        parent2: Second parent genome
        eta: Distribution index (larger value = more similar to parents)

    Returns:
        Tuple of two offspring genomes
    """
    child1 = np.zeros_like(parent1)
    child2 = np.zeros_like(parent2)

    for i in range(len(parent1)):
        if np.random.random() < 0.5:
            if abs(parent1[i] - parent2[i]) > 1e-10:
                # Calculate beta
                u = np.random.random()
                if u <= 0.5:
                    beta = (2 * u) ** (1.0 / (eta + 1))
                else:
                    beta = (1.0 / (2.0 - 2.0 * u)) ** (1.0 / (eta + 1))

                child1[i] = 0.5 * ((1 + beta) * parent1[i] + (1 - beta) * parent2[i])
                child2[i] = 0.5 * ((1 - beta) * parent1[i] + (1 + beta) * parent2[i])
            else:
                child1[i] = parent1[i]
                child2[i] = parent2[i]
        else:
            child1[i] = parent1[i]
            child2[i] = parent2[i]

    return child1, child2
