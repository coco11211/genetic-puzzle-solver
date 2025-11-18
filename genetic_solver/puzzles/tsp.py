"""Traveling Salesman Problem solver using genetic algorithms."""

import numpy as np
from typing import List, Tuple, Optional
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.operators.crossover import order_crossover, pmx_crossover
from genetic_solver.operators.mutation import swap_mutation, inversion_mutation, scramble_mutation
from genetic_solver.selection.tournament import create_tournament_selector


class TSPFitness(FitnessFunction):
    """Fitness function for Traveling Salesman Problem."""

    def __init__(self, distance_matrix: np.ndarray):
        """
        Initialize TSP fitness.

        Args:
            distance_matrix: NxN matrix of distances between cities
        """
        super().__init__(maximize=False)  # Minimize distance
        self.distance_matrix = distance_matrix
        self.n_cities = len(distance_matrix)

    def evaluate(self, genome: List[int]) -> float:
        """
        Evaluate TSP tour.

        Args:
            genome: Tour (permutation of city indices)

        Returns:
            Total tour distance (lower is better, but we negate for maximization)
        """
        total_distance = 0.0

        # Sum distances between consecutive cities
        for i in range(len(genome)):
            city1 = genome[i]
            city2 = genome[(i + 1) % len(genome)]
            total_distance += self.distance_matrix[city1][city2]

        return -total_distance  # Negate for maximization


class TSPSolver:
    """
    Genetic algorithm solver for Traveling Salesman Problem.

    The TSP is to find the shortest tour that visits all cities exactly once.
    """

    def __init__(
        self,
        distance_matrix: Optional[np.ndarray] = None,
        cities: Optional[np.ndarray] = None,
        population_size: int = 300,
        max_generations: int = 2000,
        elite_size: int = 30,
    ):
        """
        Initialize TSP solver.

        Args:
            distance_matrix: NxN distance matrix (optional)
            cities: Nx2 array of city coordinates (optional, used if distance_matrix not provided)
            population_size: GA population size
            max_generations: Maximum generations
            elite_size: Number of elite individuals
        """
        if distance_matrix is not None:
            self.distance_matrix = distance_matrix
            self.n_cities = len(distance_matrix)
            self.cities = None
        elif cities is not None:
            self.cities = cities
            self.n_cities = len(cities)
            self.distance_matrix = self._calculate_distance_matrix(cities)
        else:
            raise ValueError("Either distance_matrix or cities must be provided")

        self.fitness_func = TSPFitness(self.distance_matrix)

        # Create GA
        self.ga = GeneticAlgorithm(
            fitness_function=self.fitness_func,
            population_size=population_size,
            elite_size=elite_size,
            max_generations=max_generations,
            mutation_rate=0.05,
            crossover_rate=0.95,
            adaptive_mutation=True,
            verbose=True,
        )

        # Set operators
        self.ga.set_selection(create_tournament_selector(tournament_size=5))
        self.ga.set_crossover(order_crossover)
        self.ga.set_mutation(lambda g, r: inversion_mutation(g, r))

    def _calculate_distance_matrix(self, cities: np.ndarray) -> np.ndarray:
        """
        Calculate Euclidean distance matrix from city coordinates.

        Args:
            cities: Nx2 array of city coordinates

        Returns:
            NxN distance matrix
        """
        n = len(cities)
        dist_matrix = np.zeros((n, n))

        for i in range(n):
            for j in range(n):
                if i != j:
                    dist = np.sqrt(
                        (cities[i][0] - cities[j][0])**2 +
                        (cities[i][1] - cities[j][1])**2
                    )
                    dist_matrix[i][j] = dist

        return dist_matrix

    def _generate_random_solution(self) -> List[int]:
        """
        Generate a random tour.

        Returns:
            Random permutation of city indices
        """
        return list(np.random.permutation(self.n_cities))

    def solve(self) -> Tuple[List[int], float]:
        """
        Solve the TSP.

        Returns:
            Tuple of (best tour, tour distance)
        """
        print(f"Solving TSP with {self.n_cities} cities...")

        # Initialize population
        self.ga.initialize_population(self._generate_random_solution)

        # Run GA
        best = self.ga.run()

        # Calculate actual distance (fitness is negated)
        distance = -best.fitness

        return best.genome, distance

    def calculate_tour_distance(self, tour: List[int]) -> float:
        """
        Calculate the total distance of a tour.

        Args:
            tour: City visiting order

        Returns:
            Total tour distance
        """
        total = 0.0
        for i in range(len(tour)):
            city1 = tour[i]
            city2 = tour[(i + 1) % len(tour)]
            total += self.distance_matrix[city1][city2]
        return total

    def verify_solution(self, tour: List[int]) -> bool:
        """
        Verify if a tour is valid.

        Args:
            tour: Tour to verify

        Returns:
            True if valid, False otherwise
        """
        # Check if it's a valid permutation
        if sorted(tour) != list(range(self.n_cities)):
            return False
        return True

    @staticmethod
    def generate_random_cities(n: int, bounds: Tuple[float, float] = (0, 100)) -> np.ndarray:
        """
        Generate random city coordinates.

        Args:
            n: Number of cities
            bounds: (min, max) coordinate values

        Returns:
            Nx2 array of city coordinates
        """
        return np.random.uniform(bounds[0], bounds[1], size=(n, 2))

    def get_statistics(self):
        """Get solver statistics."""
        return self.ga.get_statistics()
