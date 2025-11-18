"""Tests for core genetic algorithm components."""

import pytest
import numpy as np
from genetic_solver.core.individual import Individual
from genetic_solver.core.population import Population
from genetic_solver.core.fitness_function import FitnessFunction
from genetic_solver.core.genetic_algorithm import GeneticAlgorithm


class SimpleFitness(FitnessFunction):
    """Simple fitness function for testing."""

    def evaluate(self, genome):
        """Sum of genome values."""
        return sum(genome)


def test_individual_creation():
    """Test individual creation and copying."""
    genome = [1, 2, 3, 4, 5]
    ind = Individual(genome, fitness=10.0)

    assert ind.genome == genome
    assert ind.fitness == 10.0
    assert ind.age == 0

    # Test copy
    ind_copy = ind.copy()
    assert ind_copy.genome == ind.genome
    assert ind_copy.fitness == ind.fitness
    assert ind_copy is not ind


def test_individual_dominance():
    """Test Pareto dominance for multi-objective optimization."""
    ind1 = Individual([1, 2, 3])
    ind1.objectives = [10.0, 20.0]

    ind2 = Individual([4, 5, 6])
    ind2.objectives = [8.0, 15.0]

    # ind1 dominates ind2
    assert ind1.dominates(ind2)
    assert not ind2.dominates(ind1)


def test_population_creation():
    """Test population creation and management."""
    individuals = [Individual([i] * 5, fitness=float(i)) for i in range(10)]
    pop = Population(individuals)

    assert len(pop) == 10
    assert pop.get_best().fitness == 9.0
    assert pop.get_worst().fitness == 0.0


def test_population_fitness_evaluation():
    """Test population fitness evaluation."""
    individuals = [Individual([i] * 5) for i in range(10)]
    pop = Population(individuals)

    fitness_func = SimpleFitness()
    pop.evaluate_fitness(fitness_func)

    # Check all individuals have fitness
    for ind in pop.individuals:
        assert ind.fitness is not None

    assert pop.get_best().fitness == 45.0  # [9,9,9,9,9]


def test_population_diversity():
    """Test population diversity calculation."""
    # Diverse population
    diverse_pop = Population([
        Individual(np.random.rand(10))
        for _ in range(20)
    ])

    # Homogeneous population
    same_genome = np.ones(10)
    homogeneous_pop = Population([
        Individual(same_genome.copy())
        for _ in range(20)
    ])

    diverse_pop.evaluate_fitness(SimpleFitness())
    homogeneous_pop.evaluate_fitness(SimpleFitness())

    div1 = diverse_pop.calculate_diversity()
    div2 = homogeneous_pop.calculate_diversity()

    assert div1 > div2


def test_genetic_algorithm_initialization():
    """Test GA initialization."""
    fitness_func = SimpleFitness()

    ga = GeneticAlgorithm(
        fitness_function=fitness_func,
        population_size=50,
        elite_size=5,
        max_generations=100
    )

    assert ga.population_size == 50
    assert ga.elite_size == 5
    assert ga.max_generations == 100


def test_genetic_algorithm_run():
    """Test basic GA run."""
    fitness_func = SimpleFitness()

    ga = GeneticAlgorithm(
        fitness_function=fitness_func,
        population_size=50,
        elite_size=5,
        max_generations=10,
        verbose=False
    )

    # Set operators
    from genetic_solver.selection.tournament import create_tournament_selector
    from genetic_solver.operators.crossover import uniform_crossover
    from genetic_solver.operators.mutation import bit_flip_mutation

    ga.set_selection(create_tournament_selector(3))
    ga.set_crossover(uniform_crossover)
    ga.set_mutation(bit_flip_mutation)

    # Initialize population
    ga.initialize_population(lambda: list(np.random.randint(0, 2, 10)))

    # Run
    best = ga.run()

    assert best is not None
    assert best.fitness is not None
    assert len(ga.stats['best_fitness']) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
