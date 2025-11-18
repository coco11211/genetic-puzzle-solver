"""Graph Coloring problem solver using genetic algorithms."""

import numpy as np
from typing import List, Tuple, Dict, Set, Optional
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.operators.crossover import uniform_crossover
from genetic_solver.operators.mutation import bit_flip_mutation
from genetic_solver.selection.tournament import create_tournament_selector


class GraphColoringFitness(FitnessFunction):
    """Fitness function for Graph Coloring problem."""

    def __init__(self, adjacency_matrix: np.ndarray, num_colors: int):
        """
        Initialize Graph Coloring fitness.

        Args:
            adjacency_matrix: NxN adjacency matrix (1 = edge, 0 = no edge)
            num_colors: Number of available colors
        """
        super().__init__(maximize=True)
        self.adjacency_matrix = adjacency_matrix
        self.num_colors = num_colors
        self.num_vertices = len(adjacency_matrix)

        # Count total edges
        self.num_edges = np.sum(adjacency_matrix) // 2  # Divide by 2 for undirected

    def evaluate(self, genome: np.ndarray) -> float:
        """
        Evaluate graph coloring.

        Fitness = number of edges with different colored endpoints.

        Args:
            genome: Color assignment (genome[i] = color of vertex i)

        Returns:
            Fitness score (higher is better)
        """
        genome = np.array(genome, dtype=int)
        valid_edges = 0

        # Count edges with different colored endpoints
        for i in range(self.num_vertices):
            for j in range(i + 1, self.num_vertices):
                if self.adjacency_matrix[i][j] == 1:
                    if genome[i] != genome[j]:
                        valid_edges += 1

        # Bonus for using fewer colors
        colors_used = len(np.unique(genome))
        color_bonus = (self.num_colors - colors_used) * 0.1

        return float(valid_edges + color_bonus)


class GraphColoringSolver:
    """
    Genetic algorithm solver for Graph Coloring Problem.

    The Graph Coloring problem is to assign colors to vertices such that
    no two adjacent vertices have the same color, using minimum colors.
    """

    def __init__(
        self,
        adjacency_matrix: np.ndarray,
        num_colors: int,
        population_size: int = 200,
        max_generations: int = 1000,
        elite_size: int = 20,
    ):
        """
        Initialize Graph Coloring solver.

        Args:
            adjacency_matrix: NxN adjacency matrix
            num_colors: Number of colors to use
            population_size: GA population size
            max_generations: Maximum generations
            elite_size: Number of elite individuals
        """
        self.adjacency_matrix = adjacency_matrix
        self.num_colors = num_colors
        self.num_vertices = len(adjacency_matrix)

        self.fitness_func = GraphColoringFitness(adjacency_matrix, num_colors)

        # Create GA
        self.ga = GeneticAlgorithm(
            fitness_function=self.fitness_func,
            population_size=population_size,
            elite_size=elite_size,
            max_generations=max_generations,
            mutation_rate=0.05,
            crossover_rate=0.9,
            adaptive_mutation=True,
            verbose=True,
        )

        # Set operators
        self.ga.set_selection(create_tournament_selector(tournament_size=3))
        self.ga.set_crossover(uniform_crossover)
        self.ga.set_mutation(self._graph_coloring_mutation)

    def _generate_random_solution(self) -> np.ndarray:
        """
        Generate a random coloring.

        Returns:
            Random color assignment
        """
        return np.random.randint(0, self.num_colors, size=self.num_vertices)

    def _graph_coloring_mutation(
        self,
        genome: np.ndarray,
        mutation_rate: float
    ) -> np.ndarray:
        """
        Custom mutation for graph coloring.

        Args:
            genome: Genome to mutate
            mutation_rate: Mutation probability

        Returns:
            Mutated genome
        """
        mutated = genome.copy()

        for i in range(len(mutated)):
            if np.random.random() < mutation_rate:
                # Change to a different random color
                mutated[i] = np.random.randint(0, self.num_colors)

        return mutated

    def solve(self) -> Tuple[np.ndarray, int, bool]:
        """
        Solve the Graph Coloring problem.

        Returns:
            Tuple of (coloring, num_conflicts, is_valid)
        """
        print(f"Solving Graph Coloring with {self.num_vertices} vertices "
              f"and {self.num_colors} colors...")

        # Initialize population
        self.ga.initialize_population(self._generate_random_solution)

        # Run GA
        best = self.ga.run()

        # Check validity and count conflicts
        num_conflicts = self.count_conflicts(best.genome)
        is_valid = (num_conflicts == 0)

        return best.genome, num_conflicts, is_valid

    def count_conflicts(self, coloring: np.ndarray) -> int:
        """
        Count the number of edge conflicts (adjacent vertices with same color).

        Args:
            coloring: Color assignment

        Returns:
            Number of conflicts
        """
        coloring = np.array(coloring, dtype=int)
        conflicts = 0

        for i in range(self.num_vertices):
            for j in range(i + 1, self.num_vertices):
                if self.adjacency_matrix[i][j] == 1:
                    if coloring[i] == coloring[j]:
                        conflicts += 1

        return conflicts

    def verify_solution(self, coloring: np.ndarray) -> bool:
        """
        Verify if a coloring is valid (no conflicts).

        Args:
            coloring: Color assignment to verify

        Returns:
            True if valid, False otherwise
        """
        return self.count_conflicts(coloring) == 0

    def get_chromatic_number_estimate(self, coloring: np.ndarray) -> int:
        """
        Get the number of colors actually used.

        Args:
            coloring: Color assignment

        Returns:
            Number of colors used
        """
        return len(np.unique(coloring))

    @staticmethod
    def generate_random_graph(
        num_vertices: int,
        edge_probability: float = 0.3
    ) -> np.ndarray:
        """
        Generate a random graph using Erdős–Rényi model.

        Args:
            num_vertices: Number of vertices
            edge_probability: Probability of edge between any two vertices

        Returns:
            Adjacency matrix
        """
        adj_matrix = np.zeros((num_vertices, num_vertices), dtype=int)

        for i in range(num_vertices):
            for j in range(i + 1, num_vertices):
                if np.random.random() < edge_probability:
                    adj_matrix[i][j] = 1
                    adj_matrix[j][i] = 1

        return adj_matrix

    @staticmethod
    def from_edge_list(num_vertices: int, edges: List[Tuple[int, int]]) -> np.ndarray:
        """
        Create adjacency matrix from edge list.

        Args:
            num_vertices: Number of vertices
            edges: List of (vertex1, vertex2) tuples

        Returns:
            Adjacency matrix
        """
        adj_matrix = np.zeros((num_vertices, num_vertices), dtype=int)

        for v1, v2 in edges:
            adj_matrix[v1][v2] = 1
            adj_matrix[v2][v1] = 1

        return adj_matrix

    def get_statistics(self):
        """Get solver statistics."""
        return self.ga.get_statistics()
