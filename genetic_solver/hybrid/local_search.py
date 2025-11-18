"""Local search algorithms for hybrid approaches."""

import numpy as np
from typing import Callable, Any, Tuple, List
from copy import deepcopy


def hill_climbing(
    solution: Any,
    fitness_func: Callable,
    max_iterations: int = 100,
    neighborhood_func: Callable = None
) -> Tuple[Any, float]:
    """
    Hill climbing local search.

    Args:
        solution: Initial solution
        fitness_func: Fitness evaluation function
        max_iterations: Maximum iterations
        neighborhood_func: Function to generate neighbors

    Returns:
        Tuple of (improved solution, fitness)
    """
    current_solution = deepcopy(solution)
    current_fitness = fitness_func(current_solution)

    if neighborhood_func is None:
        neighborhood_func = _default_neighborhood

    for _ in range(max_iterations):
        improved = False

        # Generate and evaluate neighbors
        neighbors = neighborhood_func(current_solution)

        for neighbor in neighbors:
            neighbor_fitness = fitness_func(neighbor)

            if neighbor_fitness > current_fitness:
                current_solution = neighbor
                current_fitness = neighbor_fitness
                improved = True
                break

        if not improved:
            break

    return current_solution, current_fitness


def simulated_annealing(
    solution: Any,
    fitness_func: Callable,
    initial_temp: float = 100.0,
    cooling_rate: float = 0.95,
    max_iterations: int = 1000,
    neighborhood_func: Callable = None
) -> Tuple[Any, float]:
    """
    Simulated annealing local search.

    Args:
        solution: Initial solution
        fitness_func: Fitness evaluation function
        initial_temp: Initial temperature
        cooling_rate: Temperature cooling rate (0-1)
        max_iterations: Maximum iterations
        neighborhood_func: Function to generate neighbors

    Returns:
        Tuple of (improved solution, fitness)
    """
    current_solution = deepcopy(solution)
    current_fitness = fitness_func(current_solution)
    best_solution = deepcopy(current_solution)
    best_fitness = current_fitness

    if neighborhood_func is None:
        neighborhood_func = _default_neighborhood

    temperature = initial_temp

    for iteration in range(max_iterations):
        # Generate a random neighbor
        neighbors = neighborhood_func(current_solution)
        if not neighbors:
            break

        neighbor = neighbors[np.random.randint(len(neighbors))]
        neighbor_fitness = fitness_func(neighbor)

        # Calculate acceptance probability
        if neighbor_fitness > current_fitness:
            # Always accept better solutions
            current_solution = neighbor
            current_fitness = neighbor_fitness

            if current_fitness > best_fitness:
                best_solution = deepcopy(current_solution)
                best_fitness = current_fitness
        else:
            # Accept worse solutions with probability
            delta = neighbor_fitness - current_fitness
            acceptance_prob = np.exp(delta / temperature)

            if np.random.random() < acceptance_prob:
                current_solution = neighbor
                current_fitness = neighbor_fitness

        # Cool down
        temperature *= cooling_rate

        if temperature < 1e-10:
            break

    return best_solution, best_fitness


def local_search_2opt(tour: List[int], distance_func: Callable) -> List[int]:
    """
    2-opt local search for TSP.

    Improves a tour by reversing segments.

    Args:
        tour: Current tour
        distance_func: Function to calculate tour distance

    Returns:
        Improved tour
    """
    improved = True
    best_tour = tour.copy()
    best_distance = distance_func(best_tour)

    while improved:
        improved = False

        for i in range(1, len(best_tour) - 1):
            for j in range(i + 1, len(best_tour)):
                # Create new tour by reversing segment [i:j]
                new_tour = best_tour.copy()
                new_tour[i:j] = reversed(new_tour[i:j])

                new_distance = distance_func(new_tour)

                if new_distance < best_distance:
                    best_tour = new_tour
                    best_distance = new_distance
                    improved = True
                    break

            if improved:
                break

    return best_tour


def _default_neighborhood(solution: Any) -> List[Any]:
    """
    Default neighborhood generator (swap two random elements).

    Args:
        solution: Current solution

    Returns:
        List of neighbor solutions
    """
    neighbors = []

    if isinstance(solution, (list, np.ndarray)):
        # Generate swap neighbors
        for i in range(len(solution)):
            for j in range(i + 1, len(solution)):
                neighbor = deepcopy(solution)
                if isinstance(neighbor, list):
                    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
                else:
                    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
                neighbors.append(neighbor)

    return neighbors


def tabu_search(
    solution: Any,
    fitness_func: Callable,
    max_iterations: int = 100,
    tabu_tenure: int = 10,
    neighborhood_func: Callable = None
) -> Tuple[Any, float]:
    """
    Tabu search local optimization.

    Args:
        solution: Initial solution
        fitness_func: Fitness evaluation function
        max_iterations: Maximum iterations
        tabu_tenure: Number of iterations a move stays in tabu list
        neighborhood_func: Function to generate neighbors

    Returns:
        Tuple of (best solution, fitness)
    """
    current_solution = deepcopy(solution)
    current_fitness = fitness_func(current_solution)
    best_solution = deepcopy(current_solution)
    best_fitness = current_fitness

    if neighborhood_func is None:
        neighborhood_func = _default_neighborhood

    tabu_list = []

    for iteration in range(max_iterations):
        neighbors = neighborhood_func(current_solution)

        if not neighbors:
            break

        # Find best non-tabu neighbor
        best_neighbor = None
        best_neighbor_fitness = float('-inf')

        for neighbor in neighbors:
            neighbor_hash = _hash_solution(neighbor)

            if neighbor_hash not in tabu_list:
                neighbor_fitness = fitness_func(neighbor)

                if neighbor_fitness > best_neighbor_fitness:
                    best_neighbor = neighbor
                    best_neighbor_fitness = neighbor_fitness

        if best_neighbor is None:
            break

        # Update current solution
        current_solution = best_neighbor
        current_fitness = best_neighbor_fitness

        # Update best solution
        if current_fitness > best_fitness:
            best_solution = deepcopy(current_solution)
            best_fitness = current_fitness

        # Update tabu list
        tabu_list.append(_hash_solution(current_solution))
        if len(tabu_list) > tabu_tenure:
            tabu_list.pop(0)

    return best_solution, best_fitness


def _hash_solution(solution: Any) -> int:
    """Create a hash for a solution."""
    if isinstance(solution, np.ndarray):
        return hash(solution.tobytes())
    elif isinstance(solution, list):
        return hash(tuple(solution))
    else:
        return hash(str(solution))


def variable_neighborhood_search(
    solution: Any,
    fitness_func: Callable,
    neighborhood_funcs: List[Callable],
    max_iterations: int = 100
) -> Tuple[Any, float]:
    """
    Variable Neighborhood Search (VNS).

    Systematically explores different neighborhood structures.

    Args:
        solution: Initial solution
        fitness_func: Fitness evaluation function
        neighborhood_funcs: List of neighborhood generation functions
        max_iterations: Maximum iterations

    Returns:
        Tuple of (best solution, fitness)
    """
    current_solution = deepcopy(solution)
    current_fitness = fitness_func(current_solution)

    for iteration in range(max_iterations):
        improved = False

        # Try each neighborhood structure
        for neighborhood_func in neighborhood_funcs:
            # Shake: generate random neighbor
            neighbors = neighborhood_func(current_solution)
            if not neighbors:
                continue

            neighbor = neighbors[np.random.randint(len(neighbors))]

            # Local search from neighbor
            improved_neighbor, improved_fitness = hill_climbing(
                neighbor,
                fitness_func,
                max_iterations=10,
                neighborhood_func=neighborhood_func
            )

            # Move if improvement
            if improved_fitness > current_fitness:
                current_solution = improved_neighbor
                current_fitness = improved_fitness
                improved = True
                break

        if not improved:
            break

    return current_solution, current_fitness
