# Quick Start Guide

Get started with Genetic Puzzle Solver in under 5 minutes!

## For Users (Installer Version)

### Step 1: Install
1. Download `GeneticPuzzleSolver-1.0.0-Win11-Setup.exe`
2. Run the installer
3. Follow the installation wizard
4. Done! The app is ready to use.

### Step 2: Launch
- **Desktop**: Double-click the desktop icon
- **Start Menu**: Search for "Genetic Puzzle Solver"
- **GUI**: Opens the graphical interface

### Step 3: Try Your First Puzzle

1. **Open the Sudoku tab**
2. **Click "Load Example"** - This loads a sample puzzle
3. **Click "Solve Puzzle"** - Watch it solve!
4. **View results** in the right panel

That's it! You've solved your first puzzle with genetic algorithms.

## For Developers (Source Version)

### Step 1: Prerequisites
```bash
# Ensure Python 3.8+ is installed
python --version
```

### Step 2: Install
```bash
# Clone or download the repository
git clone https://github.com/yourusername/genetic-puzzle-solver.git
cd genetic-puzzle-solver

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .
```

### Step 3: Run

**GUI Mode:**
```bash
python -m genetic_solver.gui.main_window
```

**CLI Mode:**
```bash
# Solve 8-Queens
python -m genetic_solver.cli nqueens --size 8

# Solve Sudoku
python -m genetic_solver.cli sudoku

# Launch GUI from CLI
python -m genetic_solver.cli gui
```

**Run Examples:**
```bash
python examples\example_sudoku.py
python examples\example_tsp.py
python examples\example_nqueens.py
```

### Step 4: Build Executable (Optional)
```bash
# Install build dependencies
pip install -r build_requirements.txt

# Build
build.bat

# Run
dist\genetic-solver-gui\genetic-solver-gui.exe
```

## Common Tasks

### Solve Different Puzzles

**N-Queens (8x8 board):**
- GUI: Go to N-Queens tab → Set size to 8 → Click Solve
- CLI: `genetic-solver nqueens --size 8`

**TSP (20 cities):**
- GUI: Go to TSP tab → Set cities to 20 → Click Generate & Solve
- CLI: `genetic-solver tsp --cities 20`

**Knapsack:**
- GUI: Go to Knapsack tab → Set items and capacity → Click Solve
- CLI: `genetic-solver knapsack --items 50 --capacity 100`

### Adjust Performance

**Faster (but less accurate):**
- Reduce Population Size: 200
- Reduce Max Generations: 500

**Better Quality (but slower):**
- Increase Population Size: 2000
- Increase Max Generations: 5000

**Settings Location:**
- GUI: Settings tab
- CLI: Add flags `--population 2000 --generations 5000`

### Save Results

**GUI:**
- File → Save Results
- Choose location and format

**CLI:**
```bash
genetic-solver nqueens --size 8 --output results.json
```

### View Visualizations

**GUI:**
- Settings → Enable "Show visualization plots"
- Results will display graphs automatically

**CLI:**
```bash
genetic-solver tsp --cities 20 --visualize
```

## Keyboard Shortcuts (GUI)

- **Ctrl+O**: Load Problem
- **Ctrl+S**: Save Results
- **Ctrl+Q**: Quit
- **F1**: Help
- **Ctrl+,**: Settings

## Tips for Best Results

1. **Start Small**: Begin with easier problems (8-Queens, small TSP)
2. **Experiment**: Try different population sizes
3. **Be Patient**: Large problems may take minutes
4. **Check Settings**: Ensure CPU cores set to -1 (use all)
5. **Use Examples**: Run example scripts to learn

## What to Try Next

After your first puzzle:

1. **Try Different Puzzles**: Each tab has a different problem type
2. **Adjust Parameters**: See how population/generations affect results
3. **Run Benchmarks**: Tools → Benchmark
4. **Load Custom Problems**: File → Load Problem
5. **Read Full Guide**: See USER_GUIDE.md for advanced features

## Getting Help

- **Documentation**: USER_GUIDE.md (comprehensive)
- **Examples**: `examples/` directory
- **Help Menu**: GUI → Help → Documentation
- **Command Help**: `genetic-solver --help`
- **Windows Guide**: WINDOWS11_GUIDE.md

## Troubleshooting

**App won't start:**
- Check Windows version (10 or 11)
- Run as Administrator
- Check antivirus settings

**Slow performance:**
- Reduce population size
- Reduce max generations
- Close other programs

**No solution found:**
- Increase generations
- Try running again (it's random!)
- Check problem is solvable

**Need more help?**
- See Troubleshooting section in USER_GUIDE.md
- Check log files in `%USERPROFILE%\.genetic_solver\logs\`

---

**You're ready to go!** 🎉

Start solving puzzles with the power of genetic algorithms!
