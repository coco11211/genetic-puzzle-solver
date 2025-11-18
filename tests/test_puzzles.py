"""Tests for puzzle solvers."""

import pytest
import numpy as np
from genetic_solver.puzzles.nqueens import NQueensSolver, NQueensFitness
from genetic_solver.puzzles.tsp import TSPSolver
from genetic_solver.puzzles.knapsack import KnapsackSolver


def test_nqueens_fitness():
    """Test N-Queens fitness function."""
    fitness = NQueensFitness(8)

    # Valid solution (no conflicts)
    valid_solution = [0, 4, 7, 5, 2, 6, 1, 3]
    valid_fitness = fitness.evaluate(valid_solution)

    # Invalid solution (has conflicts)
    invalid_solution = [0, 1, 2, 3, 4, 5, 6, 7]
    invalid_fitness = fitness.evaluate(invalid_solution)

    assert valid_fitness > invalid_fitness


def test_nqueens_solver():
    """Test N-Queens solver."""
    solver = NQueensSolver(n=8, population_size=100, max_generations=100)

    solution, fitness = solver.solve()

    # Should find a valid solution for 8-Queens
    assert len(solution) == 8
    assert solver.verify_solution(solution) or fitness > 40  # Close to solution


def test_tsp_distance_calculation():
    """Test TSP distance matrix calculation."""
    cities = np.array([
        [0, 0],
        [1, 0],
        [1, 1],
        [0, 1]
    ])

    solver = TSPSolver(cities=cities, population_size=50, max_generations=50)

    # Calculate distance for a known tour
    tour = [0, 1, 2, 3]
    distance = solver.calculate_tour_distance(tour)

    # Expected distance: 4 (square perimeter)
    assert abs(distance - 4.0) < 0.001


def test_tsp_solution_validity():
    """Test TSP solution validation."""
    cities = TSPSolver.generate_random_cities(10)
    solver = TSPSolver(cities=cities)

    # Valid tour
    valid_tour = list(range(10))
    assert solver.verify_solution(valid_tour)

    # Invalid tour (missing city)
    invalid_tour = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    assert not solver.verify_solution(invalid_tour)


def test_knapsack_solver():
    """Test Knapsack solver."""
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 6]
    capacity = 8

    solver = KnapsackSolver(
        weights=weights,
        values=values,
        capacity=capacity,
        population_size=50,
        max_generations=50
    )

    solution, total_value, total_weight = solver.solve()

    # Solution should be valid
    assert solver.verify_solution(solution)
    assert total_weight <= capacity


def test_knapsack_random_instance():
    """Test random Knapsack instance generation."""
    weights, values, capacity = KnapsackSolver.generate_random_instance(
        n_items=20,
        capacity_ratio=0.5
    )

    assert len(weights) == 20
    assert len(values) == 20
    assert capacity > 0
    assert capacity < sum(weights)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
