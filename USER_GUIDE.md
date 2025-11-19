# Genetic Puzzle Solver - User Guide

## Table of Contents

1. [Introduction](#introduction)
2. [Installation](#installation)
3. [Getting Started](#getting-started)
4. [Using the GUI Application](#using-the-gui-application)
5. [Using the Command-Line Interface](#using-the-command-line-interface)
6. [Puzzle Types](#puzzle-types)
7. [Advanced Features](#advanced-features)
8. [Configuration](#configuration)
9. [Troubleshooting](#troubleshooting)
10. [FAQs](#faqs)

---

## Introduction

Genetic Puzzle Solver is a comprehensive Windows 11 application that uses advanced genetic algorithms to solve various optimization puzzles. It provides both a user-friendly graphical interface and a powerful command-line interface.

### Key Features

- **Multiple Puzzle Types**: Sudoku, N-Queens, TSP, Knapsack, Graph Coloring
- **Dual Interface**: GUI and CLI for different use cases
- **Real-time Visualization**: Watch the algorithm evolve solutions
- **Benchmarking**: Compare performance across different settings
- **Customizable**: Adjust population size, generations, and more

---

## Installation

### Option 1: Windows Installer (Recommended)

1. Download `GeneticPuzzleSolver-1.0.0-Win11-Setup.exe`
2. Double-click the installer
3. Follow the installation wizard
4. Launch from Start Menu or Desktop shortcut

### Option 2: Standalone Executable

1. Download the `genetic-solver-gui` folder
2. Extract to your preferred location
3. Run `genetic-solver-gui.exe`

### Option 3: From Source

See [WINDOWS11_GUIDE.md](WINDOWS11_GUIDE.md) for detailed instructions.

---

## Getting Started

### Launching the Application

**GUI Mode:**
- Click the desktop icon, or
- Search for "Genetic Puzzle Solver" in Start Menu, or
- Run `genetic-solver-gui.exe`

**CLI Mode:**
- Open Windows Terminal or Command Prompt
- Navigate to installation directory
- Run `genetic-solver.exe --help`

### First Steps

1. **Launch the GUI** to explore the interface
2. **Try an example**: Go to the Sudoku tab and click "Load Example"
3. **Solve your first puzzle**: Click "Solve Puzzle" and watch!
4. **Experiment**: Try different population sizes and generation counts

---

## Using the GUI Application

### Main Window

The application has a modern tabbed interface with:

- **Menu Bar**: File operations, tools, and help
- **Tabs**: One for each puzzle type plus settings
- **Status Bar**: Shows current operation status

### Sudoku Solver Tab

1. **Input Puzzle**:
   - Enter numbers in the 9x9 grid (0 or empty for blank cells)
   - Or click "Load Example" for a sample puzzle
   - Or use File → Load Problem

2. **Configure Settings**:
   - Population Size: 100-5000 (default: 1000)
   - Max Generations: 100-10000 (default: 5000)

3. **Solve**:
   - Click "Solve Puzzle"
   - Watch the progress bar
   - View results in the right panel

4. **Results Display**:
   - Fitness score
   - Solution validity
   - Complete solution grid
   - Time taken
   - Generations used

### N-Queens Tab

1. **Set Board Size**: Choose N (4-100)
2. **Configure GA Parameters**:
   - Population Size
   - Max Generations
3. **Solve**: Click "Solve N-Queens"
4. **View Results**: See the solution and board visualization

### TSP Tab

1. **Specify Cities**: Enter number of cities (5-100)
2. **Generate or Load**:
   - Click "Generate & Solve" for random cities
   - Or "Load Cities" for custom coordinates
3. **View Results**: Tour distance and path

### Knapsack Tab

1. **Set Parameters**:
   - Number of Items
   - Capacity
2. **Solve**: Generate random items and solve
3. **Results**: Selected items, total value, and weight

### Graph Coloring Tab

1. **Configure**:
   - Number of Vertices
   - Number of Colors
   - Edge Probability
2. **Solve**: Generate and color the graph
3. **Results**: Coloring and conflict count

### Settings Tab

Configure application-wide settings:

- **Auto-save Results**: Automatically save solutions
- **Show Visualization Plots**: Display fitness evolution graphs
- **CPU Cores**: Number of cores to use (-1 = all)
- **Random Seed**: For reproducible results

Click "Save Settings" to persist changes.

### Menu Options

**File Menu**:
- **Load Problem**: Import puzzle from file (JSON)
- **Save Results**: Export current results
- **Exit**: Close application

**Tools Menu**:
- **Benchmark**: Run performance tests
- **Visualization**: Open advanced visualization

**Help Menu**:
- **Documentation**: View this guide
- **About**: Application information

---

## Using the Command-Line Interface

### Basic Syntax

```bash
genetic-solver [command] [options]
```

### Available Commands

#### GUI Command
```bash
genetic-solver gui
```
Launches the graphical interface.

#### Sudoku
```bash
# Solve with defaults
genetic-solver sudoku

# Solve from file
genetic-solver sudoku --input puzzle.json

# Custom parameters
genetic-solver sudoku --population 2000 --generations 10000

# Save results
genetic-solver sudoku --output solution.json

# Show visualization
genetic-solver sudoku --visualize
```

#### N-Queens
```bash
# Solve 8-Queens
genetic-solver nqueens --size 8

# Solve 16-Queens with custom settings
genetic-solver nqueens --size 16 --population 1000 --generations 2000

# Save and visualize
genetic-solver nqueens --size 12 --output result.json --visualize
```

#### TSP
```bash
# Solve 20-city TSP
genetic-solver tsp --cities 20

# Load cities from file
genetic-solver tsp --cities 30 --input cities.json

# Custom parameters
genetic-solver tsp --cities 25 --population 1000 --generations 5000 --visualize
```

#### Knapsack
```bash
# Solve with 50 items, capacity 100
genetic-solver knapsack --items 50 --capacity 100

# Load items from file
genetic-solver knapsack --items 100 --capacity 200 --input items.json
```

#### Graph Coloring
```bash
# Color graph with 30 vertices using 5 colors
genetic-solver graph --vertices 30 --colors 5

# Specify edge probability
genetic-solver graph --vertices 50 --colors 6 --edge-prob 0.4
```

#### Benchmark
```bash
# Benchmark N-Queens
genetic-solver benchmark --puzzle nqueens --sizes 8,12,16 --runs 5

# Save benchmark report
genetic-solver benchmark --puzzle tsp --sizes 10,20,30 --runs 3 --output report.json
```

### Global Options

- `--help`: Show help message
- `--version`: Show version information

### Input File Formats

**Sudoku (JSON)**:
```json
[
  [5, 3, 0, 0, 7, 0, 0, 0, 0],
  [6, 0, 0, 1, 9, 5, 0, 0, 0],
  ...
]
```

**TSP Cities (JSON)**:
```json
[
  [x1, y1],
  [x2, y2],
  ...
]
```

**Knapsack Items (JSON)**:
```json
{
  "weights": [10, 20, 30],
  "values": [60, 100, 120]
}
```

---

## Puzzle Types

### 1. Sudoku
Classic 9x9 number puzzle. Fill grid so each row, column, and 3x3 box contains digits 1-9.

**Tips**:
- More clues = faster solving
- Population size 1000-2000 works well
- Hard puzzles may need 5000+ generations

### 2. N-Queens
Place N queens on NxN chessboard so no two queens attack each other.

**Tips**:
- Larger N needs bigger population
- Usually solves quickly (<5 seconds for N≤20)
- N=8 is classic problem

### 3. Traveling Salesman Problem (TSP)
Find shortest tour visiting all cities exactly once.

**Tips**:
- 20-30 cities = good starting point
- Needs larger generation count
- Results are near-optimal, not always perfect

### 4. 0-1 Knapsack
Maximize value while staying within weight capacity.

**Tips**:
- Clear optimal solutions
- Converges quickly
- Good for benchmarking

### 5. Graph Coloring
Color graph vertices so no adjacent vertices share a color.

**Tips**:
- Harder graphs need more colors
- Edge probability affects difficulty
- 0.3 edge probability is moderate

---

## Advanced Features

### Parallel Processing

The solver uses multiple CPU cores automatically for large populations.

**Configuration**:
- GUI: Settings tab → CPU Cores
- Config file: `performance.n_jobs`

### Visualization

**Fitness Evolution**: Shows how solution quality improves over generations.

**Population Diversity**: Monitors genetic diversity to prevent premature convergence.

**Convergence Indicators**: Helps identify when algorithm has converged.

### Benchmarking

Compare genetic algorithm performance:

1. **CLI**: Use `benchmark` command
2. **GUI**: Tools → Benchmark
3. **Results**: Statistics on time, success rate, quality

### Custom Configuration

Edit `~/.genetic_solver/config.json`:

```json
{
  "solver": {
    "default_population_size": 500,
    "default_max_generations": 1000
  },
  "performance": {
    "n_jobs": 4
  }
}
```

---

## Configuration

### Configuration File Location

Windows: `C:\Users\<YourName>\.genetic_solver\config.json`

### Important Settings

**Solver Defaults**:
- `default_population_size`: Starting population
- `default_max_generations`: Maximum iterations
- `default_mutation_rate`: Mutation probability
- `random_seed`: For reproducibility

**Performance**:
- `n_jobs`: CPU cores (-1 = all)
- `use_numba`: JIT compilation
- `cache_fitness`: Fitness caching

**Output**:
- `save_results`: Auto-save solutions
- `output_dir`: Results directory
- `format`: Output format (json, csv, txt)

### Resetting Configuration

**GUI**: Settings tab → Reset to Defaults

**CLI**: Delete `~/.genetic_solver/config.json`

---

## Troubleshooting

### Application Won't Start

1. **Check Windows version**: Requires Windows 10/11
2. **Antivirus**: May need to allow the application
3. **Missing DLL**: Reinstall from installer
4. **Log files**: Check `~/.genetic_solver/logs/`

### Slow Performance

1. **Reduce population size**: Try 200-500
2. **Limit CPU cores**: Set to 2-4 instead of -1
3. **Disable visualization**: Uncheck in settings
4. **Close other programs**: Free up RAM

### No Solution Found

1. **Increase generations**: Try doubling max_generations
2. **Increase population**: Larger population = better diversity
3. **Try multiple runs**: GA is stochastic
4. **Check problem difficulty**: Some instances are very hard

### GUI Issues

1. **Window too small**: Drag corners to resize
2. **Text unreadable**: Change Windows scaling
3. **Tabs not responding**: Restart application
4. **Plots not showing**: Check settings → Show visualization plots

### CLI Issues

1. **Command not found**: Use full path to exe
2. **Permission denied**: Run as administrator
3. **Invalid arguments**: Use `--help` to see options

---

## FAQs

**Q: Is this faster than traditional solvers?**
A: For some problems (N-Queens, TSP), yes. For others (Sudoku), traditional methods may be faster but GA provides good solutions quickly.

**Q: Can I use this for my research?**
A: Yes! Licensed under MIT. Attribution appreciated.

**Q: How do I get reproducible results?**
A: Set a random seed in Settings or config file.

**Q: Can I add my own puzzles?**
A: Yes, implement the fitness function interface. See developer docs.

**Q: Does it work on Windows 10?**
A: Yes, optimized for Windows 11 but compatible with Windows 10.

**Q: How much RAM do I need?**
A: 4GB minimum, 8GB+ recommended for large problems.

**Q: Can I run headless?**
A: Yes, use CLI mode for automation and scripting.

**Q: Where are results saved?**
A: Default: `~/genetic_solver_output/` or as configured.

**Q: Can I contribute?**
A: Absolutely! See CONTRIBUTING.md for guidelines.

**Q: Is there a dark mode?**
A: Not yet, coming in future version.

---

## Support

- **Documentation**: This file and README.md
- **GitHub Issues**: Report bugs and request features
- **Examples**: See `examples/` directory
- **Logs**: Check `~/.genetic_solver/logs/` for debugging

---

## Version History

**v1.0.0** (2024)
- Initial Windows 11 release
- GUI and CLI interfaces
- 5 puzzle types
- Comprehensive visualization
- Production-ready build

---

*Thank you for using Genetic Puzzle Solver!*
