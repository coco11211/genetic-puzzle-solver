"""Plotting utilities for genetic algorithm visualization."""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
import plotly.graph_objects as go
from plotly.subplots import make_subplots


class GAPlotter:
    """
    Visualization tools for genetic algorithm statistics.

    Supports both Matplotlib and Plotly for static and interactive plots.
    """

    def __init__(self, style: str = "seaborn-v0_8-darkgrid"):
        """
        Initialize the plotter.

        Args:
            style: Matplotlib style
        """
        try:
            plt.style.use(style)
        except:
            plt.style.use('default')

        sns.set_palette("husl")
        self.fig_count = 0

    def plot_fitness_evolution(
        self,
        stats: Dict[str, List[Any]],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Plot fitness evolution over generations.

        Args:
            stats: Statistics dictionary with 'best_fitness' and 'avg_fitness'
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        generations = range(len(stats['best_fitness']))

        ax.plot(generations, stats['best_fitness'],
                label='Best Fitness', linewidth=2, color='#2E86AB')
        ax.plot(generations, stats['avg_fitness'],
                label='Average Fitness', linewidth=2, color='#A23B72', alpha=0.7)

        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Fitness', fontsize=12)
        ax.set_title('Fitness Evolution', fontsize=14, fontweight='bold')
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()

    def plot_diversity(
        self,
        stats: Dict[str, List[Any]],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Plot population diversity over generations.

        Args:
            stats: Statistics dictionary with 'diversity'
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        generations = range(len(stats['diversity']))

        ax.plot(generations, stats['diversity'],
                linewidth=2, color='#F18F01')
        ax.fill_between(generations, stats['diversity'],
                        alpha=0.3, color='#F18F01')

        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Diversity', fontsize=12)
        ax.set_title('Population Diversity Evolution', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()

    def plot_mutation_rate(
        self,
        stats: Dict[str, List[Any]],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Plot adaptive mutation rate over generations.

        Args:
            stats: Statistics dictionary with 'mutation_rate'
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        if 'mutation_rate' not in stats or not stats['mutation_rate']:
            print("No mutation rate data available")
            return

        fig, ax = plt.subplots(figsize=(10, 6))

        generations = range(len(stats['mutation_rate']))

        ax.plot(generations, stats['mutation_rate'],
                linewidth=2, color='#C73E1D')

        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Mutation Rate', fontsize=12)
        ax.set_title('Adaptive Mutation Rate', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()

    def plot_comprehensive_stats(
        self,
        stats: Dict[str, List[Any]],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Create comprehensive visualization with multiple subplots.

        Args:
            stats: Statistics dictionary
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        fig.suptitle('Genetic Algorithm Statistics', fontsize=16, fontweight='bold')

        # Fitness evolution
        ax = axes[0, 0]
        generations = range(len(stats['best_fitness']))
        ax.plot(generations, stats['best_fitness'],
                label='Best', linewidth=2, color='#2E86AB')
        ax.plot(generations, stats['avg_fitness'],
                label='Average', linewidth=2, color='#A23B72', alpha=0.7)
        ax.set_xlabel('Generation')
        ax.set_ylabel('Fitness')
        ax.set_title('Fitness Evolution')
        ax.legend()
        ax.grid(True, alpha=0.3)

        # Diversity
        ax = axes[0, 1]
        ax.plot(generations, stats['diversity'],
                linewidth=2, color='#F18F01')
        ax.fill_between(generations, stats['diversity'],
                        alpha=0.3, color='#F18F01')
        ax.set_xlabel('Generation')
        ax.set_ylabel('Diversity')
        ax.set_title('Population Diversity')
        ax.grid(True, alpha=0.3)

        # Mutation rate
        if 'mutation_rate' in stats and stats['mutation_rate']:
            ax = axes[1, 0]
            ax.plot(generations, stats['mutation_rate'],
                    linewidth=2, color='#C73E1D')
            ax.set_xlabel('Generation')
            ax.set_ylabel('Mutation Rate')
            ax.set_title('Adaptive Mutation Rate')
            ax.grid(True, alpha=0.3)

        # Generation time
        if 'generation_time' in stats and stats['generation_time']:
            ax = axes[1, 1]
            ax.plot(generations, stats['generation_time'],
                    linewidth=2, color='#6A994E')
            ax.set_xlabel('Generation')
            ax.set_ylabel('Time (seconds)')
            ax.set_title('Generation Processing Time')
            ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()

    def plot_interactive_fitness(
        self,
        stats: Dict[str, List[Any]],
        save_path: Optional[str] = None
    ) -> go.Figure:
        """
        Create interactive Plotly visualization of fitness evolution.

        Args:
            stats: Statistics dictionary
            save_path: Path to save HTML file

        Returns:
            Plotly figure object
        """
        generations = list(range(len(stats['best_fitness'])))

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=generations,
            y=stats['best_fitness'],
            mode='lines',
            name='Best Fitness',
            line=dict(color='#2E86AB', width=3)
        ))

        fig.add_trace(go.Scatter(
            x=generations,
            y=stats['avg_fitness'],
            mode='lines',
            name='Average Fitness',
            line=dict(color='#A23B72', width=2),
            opacity=0.7
        ))

        fig.update_layout(
            title='Fitness Evolution (Interactive)',
            xaxis_title='Generation',
            yaxis_title='Fitness',
            hovermode='x unified',
            template='plotly_white'
        )

        if save_path:
            fig.write_html(save_path)

        return fig

    def plot_pareto_front(
        self,
        individuals: List[Any],
        objective_names: List[str],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Plot Pareto front for multi-objective optimization.

        Args:
            individuals: List of individuals with objectives
            objective_names: Names of objectives
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        if len(objective_names) != 2:
            print("Currently only 2D Pareto fronts are supported")
            return

        objectives_1 = [ind.objectives[0] for ind in individuals]
        objectives_2 = [ind.objectives[1] for ind in individuals]

        fig, ax = plt.subplots(figsize=(10, 8))

        ax.scatter(objectives_1, objectives_2,
                  s=100, alpha=0.6, c='#2E86AB', edgecolors='black')

        ax.set_xlabel(objective_names[0], fontsize=12)
        ax.set_ylabel(objective_names[1], fontsize=12)
        ax.set_title('Pareto Front', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()

    def plot_island_comparison(
        self,
        island_stats: Dict[str, Any],
        save_path: Optional[str] = None,
        show: bool = True
    ) -> None:
        """
        Plot comparison of multiple islands.

        Args:
            island_stats: Statistics from island model
            save_path: Path to save the figure
            show: Whether to display the plot
        """
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))

        # Best fitness per island
        ax = axes[0]
        for i, island_fitness in enumerate(island_stats['best_fitness_per_island']):
            generations = range(len(island_fitness))
            ax.plot(generations, island_fitness,
                   label=f'Island {i+1}', linewidth=2, alpha=0.7)

        ax.plot(range(len(island_stats['global_best_fitness'])),
               island_stats['global_best_fitness'],
               label='Global Best', linewidth=3,
               color='black', linestyle='--')

        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Best Fitness', fontsize=12)
        ax.set_title('Island Fitness Evolution', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)

        # Diversity per island
        ax = axes[1]
        for i, island_diversity in enumerate(island_stats['diversity_per_island']):
            generations = range(len(island_diversity))
            ax.plot(generations, island_diversity,
                   label=f'Island {i+1}', linewidth=2, alpha=0.7)

        ax.set_xlabel('Generation', fontsize=12)
        ax.set_ylabel('Diversity', fontsize=12)
        ax.set_title('Island Diversity', fontsize=14, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')

        if show:
            plt.show()
        else:
            plt.close()
