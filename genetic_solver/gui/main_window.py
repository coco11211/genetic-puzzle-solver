"""Main GUI window for Genetic Puzzle Solver."""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import numpy as np
import threading
import queue
import json
from pathlib import Path
import sys

try:
    from genetic_solver.puzzles.sudoku import SudokuSolver
    from genetic_solver.puzzles.nqueens import NQueensSolver
    from genetic_solver.puzzles.tsp import TSPSolver
    from genetic_solver.puzzles.knapsack import KnapsackSolver
    from genetic_solver.puzzles.graph_coloring import GraphColoringSolver
    from genetic_solver.visualization.plotter import GAPlotter
except ImportError:
    # Fallback for when running as frozen app
    pass


class GeneticSolverApp:
    """Main application window for Genetic Puzzle Solver."""

    def __init__(self, root):
        self.root = root
        self.root.title("Genetic Puzzle Solver - Windows 11")
        self.root.geometry("1200x800")

        # Set Windows 11 styling
        self.setup_styling()

        # Variables
        self.solver = None
        self.solving = False
        self.result_queue = queue.Queue()

        # Create UI
        self.create_menu()
        self.create_widgets()

        # Status
        self.status_var = tk.StringVar(value="Ready")
        self.create_statusbar()

    def setup_styling(self):
        """Configure Windows 11 modern styling."""
        style = ttk.Style()

        # Use Windows 11 theme if available
        try:
            style.theme_use('vista')  # Modern Windows theme
        except:
            style.theme_use('clam')  # Fallback

        # Configure colors (Windows 11 inspired)
        style.configure('TNotebook', background='#f3f3f3')
        style.configure('TFrame', background='#f3f3f3')
        style.configure('TLabel', background='#f3f3f3', font=('Segoe UI', 10))
        style.configure('TButton', font=('Segoe UI', 10))
        style.configure('Header.TLabel', font=('Segoe UI', 14, 'bold'))

    def create_menu(self):
        """Create menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Load Problem", command=self.load_problem)
        file_menu.add_command(label="Save Results", command=self.save_results)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Benchmark", command=self.open_benchmark)
        tools_menu.add_command(label="Visualization", command=self.open_visualization)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Documentation", command=self.show_docs)
        help_menu.add_command(label="About", command=self.show_about)

    def create_widgets(self):
        """Create main application widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(0, weight=1)

        # Create notebook (tabbed interface)
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Create tabs
        self.create_sudoku_tab()
        self.create_nqueens_tab()
        self.create_tsp_tab()
        self.create_knapsack_tab()
        self.create_graph_coloring_tab()
        self.create_settings_tab()

    def create_sudoku_tab(self):
        """Create Sudoku solver tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="Sudoku")

        # Header
        ttk.Label(frame, text="Sudoku Solver", style='Header.TLabel').grid(
            row=0, column=0, columnspan=2, pady=10
        )

        # Input frame
        input_frame = ttk.LabelFrame(frame, text="Input Puzzle", padding="10")
        input_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        # 9x9 grid for input
        self.sudoku_entries = []
        for i in range(9):
            row_entries = []
            for j in range(9):
                entry = ttk.Entry(input_frame, width=3, font=('Courier', 12), justify='center')
                entry.grid(row=i, column=j, padx=1, pady=1)
                row_entries.append(entry)
            self.sudoku_entries.append(row_entries)

        # Buttons
        btn_frame = ttk.Frame(input_frame)
        btn_frame.grid(row=10, column=0, columnspan=9, pady=10)
        ttk.Button(btn_frame, text="Load Example", command=self.load_example_sudoku).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_sudoku).pack(side=tk.LEFT, padx=5)

        # Output frame
        output_frame = ttk.LabelFrame(frame, text="Solution & Settings", padding="10")
        output_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)

        # Parameters
        ttk.Label(output_frame, text="Population Size:").grid(row=0, column=0, sticky=tk.W)
        self.sudoku_pop_size = ttk.Spinbox(output_frame, from_=100, to=5000, width=10)
        self.sudoku_pop_size.set(1000)
        self.sudoku_pop_size.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(output_frame, text="Max Generations:").grid(row=1, column=0, sticky=tk.W)
        self.sudoku_max_gen = ttk.Spinbox(output_frame, from_=100, to=10000, width=10)
        self.sudoku_max_gen.set(5000)
        self.sudoku_max_gen.grid(row=1, column=1, padx=5, pady=2)

        # Solve button
        self.sudoku_solve_btn = ttk.Button(output_frame, text="Solve Puzzle", command=self.solve_sudoku)
        self.sudoku_solve_btn.grid(row=2, column=0, columnspan=2, pady=20)

        # Progress
        self.sudoku_progress = ttk.Progressbar(output_frame, mode='indeterminate')
        self.sudoku_progress.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Results
        ttk.Label(output_frame, text="Results:", style='Header.TLabel').grid(
            row=4, column=0, columnspan=2, pady=10
        )
        self.sudoku_result_text = scrolledtext.ScrolledText(output_frame, width=40, height=15, font=('Courier', 9))
        self.sudoku_result_text.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        frame.rowconfigure(1, weight=1)

    def create_nqueens_tab(self):
        """Create N-Queens solver tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="N-Queens")

        # Header
        ttk.Label(frame, text="N-Queens Problem", style='Header.TLabel').pack(pady=10)

        # Settings
        settings_frame = ttk.LabelFrame(frame, text="Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(settings_frame, text="Board Size (N):").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.nqueens_n = ttk.Spinbox(settings_frame, from_=4, to=100, width=10)
        self.nqueens_n.set(8)
        self.nqueens_n.grid(row=0, column=1, padx=5)

        ttk.Label(settings_frame, text="Population Size:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.nqueens_pop = ttk.Spinbox(settings_frame, from_=50, to=2000, width=10)
        self.nqueens_pop.set(500)
        self.nqueens_pop.grid(row=1, column=1, padx=5)

        ttk.Label(settings_frame, text="Max Generations:").grid(row=2, column=0, sticky=tk.W, padx=5)
        self.nqueens_gen = ttk.Spinbox(settings_frame, from_=100, to=5000, width=10)
        self.nqueens_gen.set(1000)
        self.nqueens_gen.grid(row=2, column=1, padx=5)

        # Solve button
        self.nqueens_solve_btn = ttk.Button(settings_frame, text="Solve N-Queens", command=self.solve_nqueens)
        self.nqueens_solve_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Progress
        self.nqueens_progress = ttk.Progressbar(settings_frame, mode='indeterminate')
        self.nqueens_progress.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Results
        result_frame = ttk.LabelFrame(frame, text="Results", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.nqueens_result_text = scrolledtext.ScrolledText(result_frame, width=60, height=20, font=('Courier', 10))
        self.nqueens_result_text.pack(fill=tk.BOTH, expand=True)

    def create_tsp_tab(self):
        """Create TSP solver tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="TSP")

        # Header
        ttk.Label(frame, text="Traveling Salesman Problem", style='Header.TLabel').pack(pady=10)

        # Settings
        settings_frame = ttk.LabelFrame(frame, text="Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(settings_frame, text="Number of Cities:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.tsp_cities = ttk.Spinbox(settings_frame, from_=5, to=100, width=10)
        self.tsp_cities.set(20)
        self.tsp_cities.grid(row=0, column=1, padx=5)

        ttk.Label(settings_frame, text="Population Size:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.tsp_pop = ttk.Spinbox(settings_frame, from_=100, to=2000, width=10)
        self.tsp_pop.set(500)
        self.tsp_pop.grid(row=1, column=1, padx=5)

        ttk.Label(settings_frame, text="Max Generations:").grid(row=2, column=0, sticky=tk.W, padx=5)
        self.tsp_gen = ttk.Spinbox(settings_frame, from_=100, to=5000, width=10)
        self.tsp_gen.set(2000)
        self.tsp_gen.grid(row=2, column=1, padx=5)

        # Buttons
        btn_frame = ttk.Frame(settings_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=10)
        self.tsp_solve_btn = ttk.Button(btn_frame, text="Generate & Solve", command=self.solve_tsp)
        self.tsp_solve_btn.pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Load Cities", command=self.load_cities).pack(side=tk.LEFT, padx=5)

        # Progress
        self.tsp_progress = ttk.Progressbar(settings_frame, mode='indeterminate')
        self.tsp_progress.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Results
        result_frame = ttk.LabelFrame(frame, text="Results", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.tsp_result_text = scrolledtext.ScrolledText(result_frame, width=60, height=20, font=('Courier', 10))
        self.tsp_result_text.pack(fill=tk.BOTH, expand=True)

    def create_knapsack_tab(self):
        """Create Knapsack solver tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="Knapsack")

        # Header
        ttk.Label(frame, text="0-1 Knapsack Problem", style='Header.TLabel').pack(pady=10)

        # Settings
        settings_frame = ttk.LabelFrame(frame, text="Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(settings_frame, text="Number of Items:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.knapsack_items = ttk.Spinbox(settings_frame, from_=10, to=500, width=10)
        self.knapsack_items.set(50)
        self.knapsack_items.grid(row=0, column=1, padx=5)

        ttk.Label(settings_frame, text="Capacity:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.knapsack_capacity = ttk.Spinbox(settings_frame, from_=50, to=10000, width=10)
        self.knapsack_capacity.set(100)
        self.knapsack_capacity.grid(row=1, column=1, padx=5)

        ttk.Label(settings_frame, text="Population Size:").grid(row=2, column=0, sticky=tk.W, padx=5)
        self.knapsack_pop = ttk.Spinbox(settings_frame, from_=100, to=2000, width=10)
        self.knapsack_pop.set(500)
        self.knapsack_pop.grid(row=2, column=1, padx=5)

        # Solve button
        self.knapsack_solve_btn = ttk.Button(settings_frame, text="Generate & Solve", command=self.solve_knapsack)
        self.knapsack_solve_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Progress
        self.knapsack_progress = ttk.Progressbar(settings_frame, mode='indeterminate')
        self.knapsack_progress.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Results
        result_frame = ttk.LabelFrame(frame, text="Results", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.knapsack_result_text = scrolledtext.ScrolledText(result_frame, width=60, height=20, font=('Courier', 10))
        self.knapsack_result_text.pack(fill=tk.BOTH, expand=True)

    def create_graph_coloring_tab(self):
        """Create Graph Coloring solver tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="Graph Coloring")

        # Header
        ttk.Label(frame, text="Graph Coloring Problem", style='Header.TLabel').pack(pady=10)

        # Settings
        settings_frame = ttk.LabelFrame(frame, text="Settings", padding="10")
        settings_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(settings_frame, text="Number of Vertices:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.graph_vertices = ttk.Spinbox(settings_frame, from_=10, to=200, width=10)
        self.graph_vertices.set(30)
        self.graph_vertices.grid(row=0, column=1, padx=5)

        ttk.Label(settings_frame, text="Edge Probability:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.graph_edge_prob = ttk.Entry(settings_frame, width=10)
        self.graph_edge_prob.insert(0, "0.3")
        self.graph_edge_prob.grid(row=1, column=1, padx=5)

        ttk.Label(settings_frame, text="Max Colors:").grid(row=2, column=0, sticky=tk.W, padx=5)
        self.graph_colors = ttk.Spinbox(settings_frame, from_=3, to=20, width=10)
        self.graph_colors.set(5)
        self.graph_colors.grid(row=2, column=1, padx=5)

        # Solve button
        self.graph_solve_btn = ttk.Button(settings_frame, text="Generate & Solve", command=self.solve_graph_coloring)
        self.graph_solve_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Progress
        self.graph_progress = ttk.Progressbar(settings_frame, mode='indeterminate')
        self.graph_progress.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)

        # Results
        result_frame = ttk.LabelFrame(frame, text="Results", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.graph_result_text = scrolledtext.ScrolledText(result_frame, width=60, height=20, font=('Courier', 10))
        self.graph_result_text.pack(fill=tk.BOTH, expand=True)

    def create_settings_tab(self):
        """Create settings tab."""
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text="Settings")

        # Header
        ttk.Label(frame, text="Application Settings", style='Header.TLabel').pack(pady=10)

        # General settings
        general_frame = ttk.LabelFrame(frame, text="General", padding="10")
        general_frame.pack(fill=tk.X, padx=10, pady=5)

        self.auto_save_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(general_frame, text="Auto-save results", variable=self.auto_save_var).pack(anchor=tk.W)

        self.show_plots_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(general_frame, text="Show visualization plots", variable=self.show_plots_var).pack(anchor=tk.W)

        # Advanced settings
        advanced_frame = ttk.LabelFrame(frame, text="Advanced", padding="10")
        advanced_frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(advanced_frame, text="Number of CPU Cores to Use:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.cpu_cores = ttk.Spinbox(advanced_frame, from_=1, to=16, width=10)
        self.cpu_cores.set(-1)  # -1 means use all
        self.cpu_cores.grid(row=0, column=1, padx=5)
        ttk.Label(advanced_frame, text="(-1 = use all cores)").grid(row=0, column=2, sticky=tk.W)

        ttk.Label(advanced_frame, text="Random Seed:").grid(row=1, column=0, sticky=tk.W, padx=5)
        self.random_seed = ttk.Entry(advanced_frame, width=10)
        self.random_seed.insert(0, "42")
        self.random_seed.grid(row=1, column=1, padx=5)

        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=20)
        ttk.Button(btn_frame, text="Reset to Defaults", command=self.reset_settings).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Save Settings", command=self.save_settings).pack(side=tk.LEFT, padx=5)

    def create_statusbar(self):
        """Create status bar."""
        status_frame = ttk.Frame(self.root)
        status_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))

        ttk.Label(status_frame, textvariable=self.status_var, relief=tk.SUNKEN).pack(fill=tk.X, padx=2, pady=2)

    # Solver methods
    def solve_sudoku(self):
        """Solve Sudoku puzzle."""
        if self.solving:
            messagebox.showwarning("Busy", "Already solving a puzzle!")
            return

        try:
            # Get puzzle from entries
            puzzle = np.zeros((9, 9), dtype=int)
            for i in range(9):
                for j in range(9):
                    val = self.sudoku_entries[i][j].get().strip()
                    if val:
                        puzzle[i, j] = int(val)

            # Validate
            if not np.any(puzzle):
                messagebox.showerror("Error", "Please enter a Sudoku puzzle!")
                return

            # Start solving in thread
            self.solving = True
            self.sudoku_solve_btn.config(state='disabled')
            self.sudoku_progress.start()
            self.status_var.set("Solving Sudoku...")

            thread = threading.Thread(target=self._solve_sudoku_thread, args=(puzzle,))
            thread.daemon = True
            thread.start()

            # Poll for results
            self.root.after(100, self._check_sudoku_result)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to solve: {str(e)}")
            self.solving = False
            self.sudoku_solve_btn.config(state='normal')
            self.sudoku_progress.stop()

    def _solve_sudoku_thread(self, puzzle):
        """Background thread for Sudoku solving."""
        try:
            pop_size = int(self.sudoku_pop_size.get())
            max_gen = int(self.sudoku_max_gen.get())

            solver = SudokuSolver(puzzle, population_size=pop_size, max_generations=max_gen)
            solution, fitness = solver.solve()

            is_valid = solver.verify_solution(solution)
            stats = solver.get_statistics()

            self.result_queue.put(('sudoku', solution, fitness, is_valid, stats))
        except Exception as e:
            self.result_queue.put(('error', str(e)))

    def _check_sudoku_result(self):
        """Check for Sudoku results."""
        try:
            result = self.result_queue.get_nowait()

            if result[0] == 'error':
                messagebox.showerror("Error", f"Solving failed: {result[1]}")
            else:
                _, solution, fitness, is_valid, stats = result

                # Display solution
                self.sudoku_result_text.delete('1.0', tk.END)
                self.sudoku_result_text.insert('1.0', f"Fitness: {fitness:.6f}\n")
                self.sudoku_result_text.insert(tk.END, f"Valid Solution: {'YES' if is_valid else 'NO'}\n\n")
                self.sudoku_result_text.insert(tk.END, "Solution:\n")
                for row in solution:
                    self.sudoku_result_text.insert(tk.END, ' '.join(map(str, row)) + '\n')

                self.sudoku_result_text.insert(tk.END, f"\n\nGenerations: {stats.get('generations', 'N/A')}\n")
                self.sudoku_result_text.insert(tk.END, f"Time: {stats.get('time', 0):.2f}s\n")

                # Update grid with solution
                for i in range(9):
                    for j in range(9):
                        self.sudoku_entries[i][j].delete(0, tk.END)
                        self.sudoku_entries[i][j].insert(0, str(solution[i, j]))

                self.status_var.set("Sudoku solved successfully!")

            self.solving = False
            self.sudoku_solve_btn.config(state='normal')
            self.sudoku_progress.stop()

        except queue.Empty:
            # Still solving, check again
            self.root.after(100, self._check_sudoku_result)

    def solve_nqueens(self):
        """Solve N-Queens problem."""
        if self.solving:
            messagebox.showwarning("Busy", "Already solving a puzzle!")
            return

        try:
            n = int(self.nqueens_n.get())
            pop_size = int(self.nqueens_pop.get())
            max_gen = int(self.nqueens_gen.get())

            self.solving = True
            self.nqueens_solve_btn.config(state='disabled')
            self.nqueens_progress.start()
            self.status_var.set(f"Solving {n}-Queens...")

            thread = threading.Thread(target=self._solve_nqueens_thread, args=(n, pop_size, max_gen))
            thread.daemon = True
            thread.start()

            self.root.after(100, self._check_nqueens_result)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to solve: {str(e)}")
            self.solving = False
            self.nqueens_solve_btn.config(state='normal')
            self.nqueens_progress.stop()

    def _solve_nqueens_thread(self, n, pop_size, max_gen):
        """Background thread for N-Queens solving."""
        try:
            solver = NQueensSolver(n=n, population_size=pop_size, max_generations=max_gen)
            solution, fitness = solver.solve()
            stats = solver.get_statistics()
            visualization = solver.visualize_solution(solution)

            self.result_queue.put(('nqueens', solution, fitness, stats, visualization))
        except Exception as e:
            self.result_queue.put(('error', str(e)))

    def _check_nqueens_result(self):
        """Check for N-Queens results."""
        try:
            result = self.result_queue.get_nowait()

            if result[0] == 'error':
                messagebox.showerror("Error", f"Solving failed: {result[1]}")
            else:
                _, solution, fitness, stats, visualization = result

                # Display results
                self.nqueens_result_text.delete('1.0', tk.END)
                self.nqueens_result_text.insert('1.0', f"Fitness: {fitness:.6f}\n")
                self.nqueens_result_text.insert(tk.END, f"Solution: {solution}\n\n")
                self.nqueens_result_text.insert(tk.END, "Board Visualization:\n")
                self.nqueens_result_text.insert(tk.END, visualization)
                self.nqueens_result_text.insert(tk.END, f"\n\nGenerations: {stats.get('generations', 'N/A')}\n")
                self.nqueens_result_text.insert(tk.END, f"Time: {stats.get('time', 0):.2f}s\n")

                self.status_var.set("N-Queens solved successfully!")

            self.solving = False
            self.nqueens_solve_btn.config(state='normal')
            self.nqueens_progress.stop()

        except queue.Empty:
            self.root.after(100, self._check_nqueens_result)

    def solve_tsp(self):
        """Solve TSP problem."""
        if self.solving:
            messagebox.showwarning("Busy", "Already solving a puzzle!")
            return

        try:
            num_cities = int(self.tsp_cities.get())
            pop_size = int(self.tsp_pop.get())
            max_gen = int(self.tsp_gen.get())

            self.solving = True
            self.tsp_solve_btn.config(state='disabled')
            self.tsp_progress.start()
            self.status_var.set(f"Solving TSP with {num_cities} cities...")

            thread = threading.Thread(target=self._solve_tsp_thread, args=(num_cities, pop_size, max_gen))
            thread.daemon = True
            thread.start()

            self.root.after(100, self._check_tsp_result)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to solve: {str(e)}")
            self.solving = False
            self.tsp_solve_btn.config(state='normal')
            self.tsp_progress.stop()

    def _solve_tsp_thread(self, num_cities, pop_size, max_gen):
        """Background thread for TSP solving."""
        try:
            cities = TSPSolver.generate_random_cities(num_cities)
            solver = TSPSolver(cities=cities, population_size=pop_size, max_generations=max_gen)
            tour, distance = solver.solve()
            stats = solver.get_statistics()

            self.result_queue.put(('tsp', tour, distance, cities, stats))
        except Exception as e:
            self.result_queue.put(('error', str(e)))

    def _check_tsp_result(self):
        """Check for TSP results."""
        try:
            result = self.result_queue.get_nowait()

            if result[0] == 'error':
                messagebox.showerror("Error", f"Solving failed: {result[1]}")
            else:
                _, tour, distance, cities, stats = result

                # Display results
                self.tsp_result_text.delete('1.0', tk.END)
                self.tsp_result_text.insert('1.0', f"Tour Distance: {distance:.2f}\n")
                self.tsp_result_text.insert(tk.END, f"Tour: {tour}\n\n")
                self.tsp_result_text.insert(tk.END, "Cities (x, y):\n")
                for i, city in enumerate(cities):
                    self.tsp_result_text.insert(tk.END, f"City {i}: ({city[0]:.2f}, {city[1]:.2f})\n")
                self.tsp_result_text.insert(tk.END, f"\n\nGenerations: {stats.get('generations', 'N/A')}\n")
                self.tsp_result_text.insert(tk.END, f"Time: {stats.get('time', 0):.2f}s\n")

                self.status_var.set("TSP solved successfully!")

            self.solving = False
            self.tsp_solve_btn.config(state='normal')
            self.tsp_progress.stop()

        except queue.Empty:
            self.root.after(100, self._check_tsp_result)

    def solve_knapsack(self):
        """Solve Knapsack problem."""
        if self.solving:
            messagebox.showwarning("Busy", "Already solving a puzzle!")
            return

        try:
            num_items = int(self.knapsack_items.get())
            capacity = int(self.knapsack_capacity.get())
            pop_size = int(self.knapsack_pop.get())

            self.solving = True
            self.knapsack_solve_btn.config(state='disabled')
            self.knapsack_progress.start()
            self.status_var.set(f"Solving Knapsack with {num_items} items...")

            thread = threading.Thread(target=self._solve_knapsack_thread, args=(num_items, capacity, pop_size))
            thread.daemon = True
            thread.start()

            self.root.after(100, self._check_knapsack_result)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to solve: {str(e)}")
            self.solving = False
            self.knapsack_solve_btn.config(state='disabled')
            self.knapsack_progress.stop()

    def _solve_knapsack_thread(self, num_items, capacity, pop_size):
        """Background thread for Knapsack solving."""
        try:
            # Generate random items
            np.random.seed(int(self.random_seed.get()) if self.random_seed.get() else None)
            weights = np.random.randint(1, capacity // 4, num_items)
            values = np.random.randint(10, 100, num_items)

            solver = KnapsackSolver(
                weights=weights,
                values=values,
                capacity=capacity,
                population_size=pop_size,
                max_generations=1000
            )
            solution, total_value = solver.solve()
            stats = solver.get_statistics()

            total_weight = np.sum(weights[solution == 1])

            self.result_queue.put(('knapsack', solution, total_value, total_weight, weights, values, stats))
        except Exception as e:
            self.result_queue.put(('error', str(e)))

    def _check_knapsack_result(self):
        """Check for Knapsack results."""
        try:
            result = self.result_queue.get_nowait()

            if result[0] == 'error':
                messagebox.showerror("Error", f"Solving failed: {result[1]}")
            else:
                _, solution, total_value, total_weight, weights, values, stats = result

                # Display results
                self.knapsack_result_text.delete('1.0', tk.END)
                self.knapsack_result_text.insert('1.0', f"Total Value: {total_value}\n")
                self.knapsack_result_text.insert(tk.END, f"Total Weight: {total_weight}\n")
                self.knapsack_result_text.insert(tk.END, f"Capacity: {int(self.knapsack_capacity.get())}\n\n")
                self.knapsack_result_text.insert(tk.END, "Selected Items:\n")
                selected_indices = np.where(solution == 1)[0]
                for idx in selected_indices:
                    self.knapsack_result_text.insert(tk.END, f"Item {idx}: weight={weights[idx]}, value={values[idx]}\n")
                self.knapsack_result_text.insert(tk.END, f"\n\nGenerations: {stats.get('generations', 'N/A')}\n")
                self.knapsack_result_text.insert(tk.END, f"Time: {stats.get('time', 0):.2f}s\n")

                self.status_var.set("Knapsack solved successfully!")

            self.solving = False
            self.knapsack_solve_btn.config(state='normal')
            self.knapsack_progress.stop()

        except queue.Empty:
            self.root.after(100, self._check_knapsack_result)

    def solve_graph_coloring(self):
        """Solve Graph Coloring problem."""
        if self.solving:
            messagebox.showwarning("Busy", "Already solving a puzzle!")
            return

        try:
            num_vertices = int(self.graph_vertices.get())
            edge_prob = float(self.graph_edge_prob.get())
            max_colors = int(self.graph_colors.get())

            self.solving = True
            self.graph_solve_btn.config(state='disabled')
            self.graph_progress.start()
            self.status_var.set(f"Solving Graph Coloring with {num_vertices} vertices...")

            thread = threading.Thread(target=self._solve_graph_coloring_thread,
                                    args=(num_vertices, edge_prob, max_colors))
            thread.daemon = True
            thread.start()

            self.root.after(100, self._check_graph_coloring_result)

        except Exception as e:
            messagebox.showerror("Error", f"Failed to solve: {str(e)}")
            self.solving = False
            self.graph_solve_btn.config(state='normal')
            self.graph_progress.stop()

    def _solve_graph_coloring_thread(self, num_vertices, edge_prob, max_colors):
        """Background thread for Graph Coloring solving."""
        try:
            # Generate random graph
            graph = GraphColoringSolver.generate_random_graph(num_vertices, edge_prob)

            solver = GraphColoringSolver(
                graph=graph,
                num_colors=max_colors,
                population_size=500,
                max_generations=1000
            )
            coloring, num_conflicts = solver.solve()
            stats = solver.get_statistics()

            self.result_queue.put(('graph', coloring, num_conflicts, graph, stats))
        except Exception as e:
            self.result_queue.put(('error', str(e)))

    def _check_graph_coloring_result(self):
        """Check for Graph Coloring results."""
        try:
            result = self.result_queue.get_nowait()

            if result[0] == 'error':
                messagebox.showerror("Error", f"Solving failed: {result[1]}")
            else:
                _, coloring, num_conflicts, graph, stats = result

                # Display results
                self.graph_result_text.delete('1.0', tk.END)
                self.graph_result_text.insert('1.0', f"Number of Conflicts: {num_conflicts}\n")
                self.graph_result_text.insert(tk.END, f"Valid Coloring: {'YES' if num_conflicts == 0 else 'NO'}\n\n")
                self.graph_result_text.insert(tk.END, f"Coloring: {coloring}\n\n")
                self.graph_result_text.insert(tk.END, f"Colors Used: {len(set(coloring))}\n")
                self.graph_result_text.insert(tk.END, f"Edges: {len(graph)}\n")
                self.graph_result_text.insert(tk.END, f"\n\nGenerations: {stats.get('generations', 'N/A')}\n")
                self.graph_result_text.insert(tk.END, f"Time: {stats.get('time', 0):.2f}s\n")

                self.status_var.set("Graph Coloring solved successfully!")

            self.solving = False
            self.graph_solve_btn.config(state='normal')
            self.graph_progress.stop()

        except queue.Empty:
            self.root.after(100, self._check_graph_coloring_result)

    # Helper methods
    def load_example_sudoku(self):
        """Load an example Sudoku puzzle."""
        # Classic example puzzle
        puzzle = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]

        for i in range(9):
            for j in range(9):
                self.sudoku_entries[i][j].delete(0, tk.END)
                if puzzle[i][j] != 0:
                    self.sudoku_entries[i][j].insert(0, str(puzzle[i][j]))

    def clear_sudoku(self):
        """Clear Sudoku grid."""
        for i in range(9):
            for j in range(9):
                self.sudoku_entries[i][j].delete(0, tk.END)

    def load_problem(self):
        """Load problem from file."""
        filename = filedialog.askopenfilename(
            title="Load Problem",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                messagebox.showinfo("Success", f"Loaded problem from {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load: {str(e)}")

    def save_results(self):
        """Save results to file."""
        filename = filedialog.asksaveasfilename(
            title="Save Results",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                # Get current tab content
                current_tab = self.notebook.select()
                tab_name = self.notebook.tab(current_tab, "text")

                with open(filename, 'w') as f:
                    f.write(f"Genetic Puzzle Solver Results - {tab_name}\n")
                    f.write("=" * 60 + "\n\n")
                    # Add results based on current tab

                messagebox.showinfo("Success", f"Results saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {str(e)}")

    def load_cities(self):
        """Load cities from file for TSP."""
        filename = filedialog.askopenfilename(
            title="Load Cities",
            filetypes=[("JSON files", "*.json"), ("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            try:
                # Implementation depends on file format
                messagebox.showinfo("Info", "Load cities feature coming soon!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load: {str(e)}")

    def open_benchmark(self):
        """Open benchmark tool."""
        messagebox.showinfo("Benchmark", "Benchmark tool will open in a new window.\nFeature coming soon!")

    def open_visualization(self):
        """Open visualization tool."""
        messagebox.showinfo("Visualization", "Visualization tool will open in a new window.\nFeature coming soon!")

    def show_docs(self):
        """Show documentation."""
        doc_text = """
Genetic Puzzle Solver - Documentation

This application uses genetic algorithms to solve various optimization puzzles:

1. Sudoku: Classic 9x9 Sudoku puzzles
2. N-Queens: Place N queens on NxN chessboard
3. TSP: Find shortest tour visiting all cities
4. Knapsack: Maximize value within weight capacity
5. Graph Coloring: Color graph with minimum conflicts

For detailed documentation, see README.md in the installation directory.
        """
        messagebox.showinfo("Documentation", doc_text)

    def show_about(self):
        """Show about dialog."""
        about_text = """
Genetic Puzzle Solver v1.0.0
Windows 11 Edition

A comprehensive genetic algorithm framework for solving
complex optimization puzzles.

Features:
- Multiple puzzle types
- Advanced genetic operators
- Real-time visualization
- Performance benchmarking

© 2024 Genetic Algorithm Research Team
Licensed under MIT License
        """
        messagebox.showinfo("About", about_text)

    def reset_settings(self):
        """Reset settings to defaults."""
        if messagebox.askyesno("Confirm", "Reset all settings to defaults?"):
            self.auto_save_var.set(True)
            self.show_plots_var.set(True)
            self.cpu_cores.delete(0, tk.END)
            self.cpu_cores.insert(0, "-1")
            self.random_seed.delete(0, tk.END)
            self.random_seed.insert(0, "42")
            self.status_var.set("Settings reset to defaults")

    def save_settings(self):
        """Save settings to file."""
        settings = {
            'auto_save': self.auto_save_var.get(),
            'show_plots': self.show_plots_var.get(),
            'cpu_cores': self.cpu_cores.get(),
            'random_seed': self.random_seed.get()
        }

        try:
            settings_path = Path.home() / '.genetic_solver' / 'settings.json'
            settings_path.parent.mkdir(exist_ok=True)
            with open(settings_path, 'w') as f:
                json.dump(settings, f, indent=2)
            self.status_var.set("Settings saved")
            messagebox.showinfo("Success", "Settings saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")


def main():
    """Main entry point for GUI application."""
    root = tk.Tk()
    app = GeneticSolverApp(root)

    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')

    root.mainloop()


if __name__ == '__main__':
    main()
