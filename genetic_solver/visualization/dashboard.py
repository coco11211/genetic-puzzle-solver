"""Real-time statistics dashboard using Dash."""

import dash
from dash import dcc, html
from dash.dependencies import Input, Output, State
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import dash_bootstrap_components as dbc
from typing import Dict, List, Any, Optional
import numpy as np
import threading
import time


class GADashboard:
    """
    Real-time dashboard for monitoring genetic algorithm progress.

    Features:
    - Live fitness evolution plot
    - Population diversity monitoring
    - Convergence indicators
    - Statistics summary
    - Multi-run comparison
    """

    def __init__(self, title: str = "Genetic Algorithm Dashboard", port: int = 8050):
        """
        Initialize the dashboard.

        Args:
            title: Dashboard title
            port: Port to run the dashboard on
        """
        self.title = title
        self.port = port
        self.app = dash.Dash(
            __name__,
            external_stylesheets=[dbc.themes.BOOTSTRAP]
        )
        self.stats_history: List[Dict[str, Any]] = []
        self.update_interval = 1000  # milliseconds

        self._setup_layout()
        self._setup_callbacks()

    def _setup_layout(self):
        """Setup the dashboard layout."""
        self.app.layout = dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H1(self.title, className="text-center mb-4")
                ])
            ]),

            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Fitness Evolution"),
                        dbc.CardBody([
                            dcc.Graph(id='fitness-graph')
                        ])
                    ])
                ], width=8),

                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Statistics"),
                        dbc.CardBody([
                            html.Div(id='stats-display')
                        ])
                    ])
                ], width=4)
            ], className="mb-4"),

            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Population Diversity"),
                        dbc.CardBody([
                            dcc.Graph(id='diversity-graph')
                        ])
                    ])
                ], width=6),

                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Convergence Indicators"),
                        dbc.CardBody([
                            dcc.Graph(id='convergence-graph')
                        ])
                    ])
                ], width=6)
            ], className="mb-4"),

            dbc.Row([
                dbc.Col([
                    dbc.Card([
                        dbc.CardHeader("Performance Metrics"),
                        dbc.CardBody([
                            dcc.Graph(id='performance-graph')
                        ])
                    ])
                ])
            ]),

            dcc.Interval(
                id='interval-component',
                interval=self.update_interval,
                n_intervals=0
            ),

            dcc.Store(id='stats-store', data=[])
        ], fluid=True)

    def _setup_callbacks(self):
        """Setup dashboard callbacks."""

        @self.app.callback(
            Output('stats-store', 'data'),
            Input('interval-component', 'n_intervals'),
            State('stats-store', 'data')
        )
        def update_stats_store(n, current_data):
            """Update the statistics store."""
            if self.stats_history:
                return self.stats_history[-100:]  # Keep last 100 updates
            return current_data

        @self.app.callback(
            Output('fitness-graph', 'figure'),
            Input('stats-store', 'data')
        )
        def update_fitness_graph(stats_data):
            """Update fitness evolution graph."""
            fig = go.Figure()

            if stats_data and len(stats_data) > 0:
                latest_stats = stats_data[-1]

                if 'best_fitness' in latest_stats:
                    generations = list(range(len(latest_stats['best_fitness'])))

                    fig.add_trace(go.Scatter(
                        x=generations,
                        y=latest_stats['best_fitness'],
                        mode='lines',
                        name='Best Fitness',
                        line=dict(color='#2E86AB', width=3)
                    ))

                    if 'avg_fitness' in latest_stats:
                        fig.add_trace(go.Scatter(
                            x=generations,
                            y=latest_stats['avg_fitness'],
                            mode='lines',
                            name='Average Fitness',
                            line=dict(color='#A23B72', width=2),
                            opacity=0.7
                        ))

            fig.update_layout(
                xaxis_title='Generation',
                yaxis_title='Fitness',
                hovermode='x unified',
                template='plotly_white',
                height=400
            )

            return fig

        @self.app.callback(
            Output('diversity-graph', 'figure'),
            Input('stats-store', 'data')
        )
        def update_diversity_graph(stats_data):
            """Update diversity graph."""
            fig = go.Figure()

            if stats_data and len(stats_data) > 0:
                latest_stats = stats_data[-1]

                if 'diversity' in latest_stats:
                    generations = list(range(len(latest_stats['diversity'])))

                    fig.add_trace(go.Scatter(
                        x=generations,
                        y=latest_stats['diversity'],
                        mode='lines',
                        fill='tozeroy',
                        name='Diversity',
                        line=dict(color='#F18F01', width=2)
                    ))

            fig.update_layout(
                xaxis_title='Generation',
                yaxis_title='Diversity',
                template='plotly_white',
                height=300
            )

            return fig

        @self.app.callback(
            Output('convergence-graph', 'figure'),
            Input('stats-store', 'data')
        )
        def update_convergence_graph(stats_data):
            """Update convergence indicators graph."""
            fig = go.Figure()

            if stats_data and len(stats_data) > 0:
                latest_stats = stats_data[-1]

                if 'best_fitness' in latest_stats and len(latest_stats['best_fitness']) > 1:
                    # Calculate fitness improvement rate
                    fitness = np.array(latest_stats['best_fitness'])
                    improvement = np.diff(fitness)
                    generations = list(range(len(improvement)))

                    fig.add_trace(go.Scatter(
                        x=generations,
                        y=improvement,
                        mode='lines',
                        name='Fitness Improvement',
                        line=dict(color='#6A994E', width=2)
                    ))

                    # Add zero line
                    fig.add_hline(y=0, line_dash="dash", line_color="gray")

            fig.update_layout(
                xaxis_title='Generation',
                yaxis_title='Improvement Rate',
                template='plotly_white',
                height=300
            )

            return fig

        @self.app.callback(
            Output('performance-graph', 'figure'),
            Input('stats-store', 'data')
        )
        def update_performance_graph(stats_data):
            """Update performance metrics graph."""
            fig = go.Figure()

            if stats_data and len(stats_data) > 0:
                latest_stats = stats_data[-1]

                if 'generation_time' in latest_stats and latest_stats['generation_time']:
                    generations = list(range(len(latest_stats['generation_time'])))

                    fig.add_trace(go.Scatter(
                        x=generations,
                        y=latest_stats['generation_time'],
                        mode='lines',
                        name='Generation Time',
                        line=dict(color='#C73E1D', width=2)
                    ))

            fig.update_layout(
                xaxis_title='Generation',
                yaxis_title='Time (seconds)',
                template='plotly_white',
                height=300
            )

            return fig

        @self.app.callback(
            Output('stats-display', 'children'),
            Input('stats-store', 'data')
        )
        def update_stats_display(stats_data):
            """Update statistics display."""
            if not stats_data or len(stats_data) == 0:
                return html.Div("No data available")

            latest_stats = stats_data[-1]

            stats_items = []

            if 'best_fitness' in latest_stats and latest_stats['best_fitness']:
                best_fitness = latest_stats['best_fitness'][-1]
                stats_items.append(
                    html.Div([
                        html.H5("Best Fitness"),
                        html.H3(f"{best_fitness:.6f}", className="text-primary")
                    ], className="mb-3")
                )

            if 'avg_fitness' in latest_stats and latest_stats['avg_fitness']:
                avg_fitness = latest_stats['avg_fitness'][-1]
                stats_items.append(
                    html.Div([
                        html.H5("Average Fitness"),
                        html.H4(f"{avg_fitness:.6f}")
                    ], className="mb-3")
                )

            if 'diversity' in latest_stats and latest_stats['diversity']:
                diversity = latest_stats['diversity'][-1]
                stats_items.append(
                    html.Div([
                        html.H5("Diversity"),
                        html.H4(f"{diversity:.6f}")
                    ], className="mb-3")
                )

            if 'best_fitness' in latest_stats:
                generation = len(latest_stats['best_fitness'])
                stats_items.append(
                    html.Div([
                        html.H5("Generation"),
                        html.H4(f"{generation}")
                    ], className="mb-3")
                )

            return html.Div(stats_items)

    def update_stats(self, stats: Dict[str, Any]):
        """
        Update the dashboard with new statistics.

        Args:
            stats: Statistics dictionary from GA
        """
        self.stats_history.append(stats.copy())

    def run(self, debug: bool = False, threaded: bool = False):
        """
        Run the dashboard server.

        Args:
            debug: Run in debug mode
            threaded: Run in separate thread
        """
        if threaded:
            thread = threading.Thread(
                target=lambda: self.app.run_server(
                    debug=debug,
                    port=self.port,
                    use_reloader=False
                )
            )
            thread.daemon = True
            thread.start()
            time.sleep(2)  # Wait for server to start
            print(f"Dashboard running at http://localhost:{self.port}")
        else:
            self.app.run_server(debug=debug, port=self.port)

    def get_app(self):
        """Get the Dash app instance."""
        return self.app
