"""Traditional (non-GA) solver implementations for performance comparison."""

import numpy as np
from typing import List, Tuple, Optional, Set
import itertools


class BacktrackingSudokuSolver:
    """Traditional backtracking solver for Sudoku."""

    @staticmethod
    def solve(grid: np.ndarray) -> Tuple[Optional[np.ndarray], float, int]:
        """
        Solve Sudoku using backtracking.

        Returns:
            Tuple of (solution, quality, iterations)
        """
        solution = grid.copy()
        size = len(grid)
        iterations = [0]

        def is_valid(row, col, num):
            # Check row
            if num in solution[row, :]:
                return False

            # Check column
            if num in solution[:, col]:
                return False

            # Check box
            box_size = int(np.sqrt(size))
            box_row, box_col = row - row % box_size, col - col % box_size
            if num in solution[box_row:box_row+box_size, box_col:box_col+box_size]:
                return False

            return True

        def solve_backtrack():
            iterations[0] += 1

            # Find empty cell
            for i in range(size):
                for j in range(size):
                    if solution[i, j] == 0:
                        for num in range(1, size + 1):
                            if is_valid(i, j, num):
                                solution[i, j] = num

                                if solve_backtrack():
                                    return True

                                solution[i, j] = 0

                        return False

            return True

        success = solve_backtrack()

        if success:
            quality = 243.0  # Perfect score for 9x9
        else:
            quality = 0.0

        return solution if success else None, quality, iterations[0]


class BacktrackingNQueens:
    """Traditional backtracking solver for N-Queens."""

    @staticmethod
    def solve(n: int) -> Tuple[Optional[List[int]], float, int]:
        """
        Solve N-Queens using backtracking.

        Returns:
            Tuple of (solution, quality, iterations)
        """
        solution = [-1] * n
        iterations = [0]

        def is_safe(row, col):
            for i in range(row):
                if solution[i] == col or \
                   abs(solution[i] - col) == abs(i - row):
                    return False
            return True

        def solve_backtrack(row):
            iterations[0] += 1

            if row == n:
                return True

            for col in range(n):
                if is_safe(row, col):
                    solution[row] = col

                    if solve_backtrack(row + 1):
                        return True

                    solution[row] = -1

            return False

        success = solve_backtrack(0)

        if success:
            quality = n * (n - 1)  # Perfect score
        else:
            quality = 0.0

        return solution if success else None, quality, iterations[0]


class BranchAndBoundTSP:
    """Branch and Bound solver for small TSP instances."""

    @staticmethod
    def solve(distance_matrix: np.ndarray, max_cities: int = 10) -> Tuple[Optional[List[int]], float, int]:
        """
        Solve TSP using Branch and Bound (only for small instances).

        Returns:
            Tuple of (solution, quality, iterations)
        """
        n = len(distance_matrix)

        if n > max_cities:
            # Fall back to greedy for larger instances
            return BranchAndBoundTSP.greedy_solve(distance_matrix)

        best_tour = None
        best_distance = float('inf')
        iterations = [0]

        def calculate_distance(tour):
            dist = 0
            for i in range(len(tour)):
                dist += distance_matrix[tour[i]][tour[(i + 1) % len(tour)]]
            return dist

        # Try all permutations (only feasible for small n)
        for perm in itertools.permutations(range(n)):
            iterations[0] += 1
            dist = calculate_distance(perm)

            if dist < best_distance:
                best_distance = dist
                best_tour = list(perm)

        quality = -best_distance  # Negative because we want to minimize

        return best_tour, quality, iterations[0]

    @staticmethod
    def greedy_solve(distance_matrix: np.ndarray) -> Tuple[List[int], float, int]:
        """Greedy nearest neighbor heuristic for TSP."""
        n = len(distance_matrix)
        unvisited = set(range(1, n))
        tour = [0]
        iterations = 0

        while unvisited:
            iterations += 1
            current = tour[-1]
            nearest = min(unvisited, key=lambda x: distance_matrix[current][x])
            tour.append(nearest)
            unvisited.remove(nearest)

        # Calculate distance
        distance = 0
        for i in range(n):
            distance += distance_matrix[tour[i]][tour[(i + 1) % n]]

        quality = -distance

        return tour, quality, iterations


class DynamicProgrammingKnapsack:
    """Dynamic Programming solver for 0-1 Knapsack."""

    @staticmethod
    def solve(weights: List[float], values: List[float], capacity: float) -> Tuple[np.ndarray, float, int]:
        """
        Solve Knapsack using Dynamic Programming.

        Returns:
            Tuple of (solution, quality, iterations)
        """
        n = len(weights)

        # Convert to integer weights for DP
        scale = 100
        int_weights = [int(w * scale) for w in weights]
        int_capacity = int(capacity * scale)

        # DP table
        dp = [[0 for _ in range(int_capacity + 1)] for _ in range(n + 1)]
        iterations = 0

        # Build table
        for i in range(1, n + 1):
            for w in range(int_capacity + 1):
                iterations += 1

                if int_weights[i-1] <= w:
                    dp[i][w] = max(
                        dp[i-1][w],
                        dp[i-1][w - int_weights[i-1]] + values[i-1]
                    )
                else:
                    dp[i][w] = dp[i-1][w]

        # Backtrack to find solution
        solution = np.zeros(n, dtype=int)
        w = int_capacity
        for i in range(n, 0, -1):
            if dp[i][w] != dp[i-1][w]:
                solution[i-1] = 1
                w -= int_weights[i-1]

        quality = dp[n][int_capacity]

        return solution, quality, iterations


class GreedyGraphColoring:
    """Greedy algorithm for Graph Coloring."""

    @staticmethod
    def solve(adjacency_matrix: np.ndarray, num_colors: int) -> Tuple[np.ndarray, float, int]:
        """
        Solve Graph Coloring using greedy algorithm.

        Returns:
            Tuple of (coloring, quality, iterations)
        """
        n = len(adjacency_matrix)
        coloring = np.zeros(n, dtype=int)
        iterations = 0

        for vertex in range(n):
            iterations += 1

            # Find available colors
            neighbor_colors = set()
            for neighbor in range(n):
                if adjacency_matrix[vertex][neighbor] == 1:
                    neighbor_colors.add(coloring[neighbor])

            # Assign smallest available color
            for color in range(num_colors):
                if color not in neighbor_colors:
                    coloring[vertex] = color
                    break

        # Calculate quality (number of valid edges)
        valid_edges = 0
        total_edges = 0

        for i in range(n):
            for j in range(i + 1, n):
                if adjacency_matrix[i][j] == 1:
                    total_edges += 1
                    if coloring[i] != coloring[j]:
                        valid_edges += 1

        quality = valid_edges
        if total_edges > 0:
            quality += (num_colors - len(np.unique(coloring))) * 0.1

        return coloring, quality, iterations


class SimulatedAnnealingTSP:
    """Simulated Annealing for TSP (baseline heuristic)."""

    @staticmethod
    def solve(
        distance_matrix: np.ndarray,
        initial_temp: float = 1000,
        cooling_rate: float = 0.995,
        max_iterations: int = 10000
    ) -> Tuple[List[int], float, int]:
        """
        Solve TSP using Simulated Annealing.

        Returns:
            Tuple of (tour, quality, iterations)
        """
        n = len(distance_matrix)

        # Initial random tour
        current_tour = list(np.random.permutation(n))

        def tour_distance(tour):
            dist = 0
            for i in range(len(tour)):
                dist += distance_matrix[tour[i]][tour[(i + 1) % len(tour)]]
            return dist

        current_distance = tour_distance(current_tour)
        best_tour = current_tour.copy()
        best_distance = current_distance

        temp = initial_temp
        iterations = 0

        while iterations < max_iterations and temp > 1e-8:
            iterations += 1

            # Generate neighbor (2-opt swap)
            i, j = sorted(np.random.choice(n, 2, replace=False))
            new_tour = current_tour.copy()
            new_tour[i:j] = reversed(new_tour[i:j])

            new_distance = tour_distance(new_tour)

            # Accept or reject
            if new_distance < current_distance or \
               np.random.random() < np.exp((current_distance - new_distance) / temp):
                current_tour = new_tour
                current_distance = new_distance

                if current_distance < best_distance:
                    best_tour = current_tour.copy()
                    best_distance = current_distance

            # Cool down
            temp *= cooling_rate

        quality = -best_distance

        return best_tour, quality, iterations
