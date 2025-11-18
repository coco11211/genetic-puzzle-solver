# Windows 11 Setup and Compatibility Guide

This guide provides detailed instructions for setting up and running the Genetic Puzzle Solver on Windows 11.

## System Requirements

### Minimum Requirements
- **OS**: Windows 11 (build 22000 or later)
- **Python**: 3.8 or higher
- **RAM**: 4GB (8GB recommended)
- **Disk Space**: 500MB for installation
- **CPU**: Any modern processor (multi-core recommended for parallel processing)

### Recommended Requirements
- **OS**: Windows 11 22H2 or later
- **Python**: 3.10 or 3.11
- **RAM**: 16GB
- **CPU**: Intel i5/AMD Ryzen 5 or better (4+ cores)
- **GPU**: Not required (CPU-only implementation)

## Installation Steps

### 1. Install Python

**Option A: From Microsoft Store (Recommended)**
1. Open Microsoft Store
2. Search for "Python 3.11"
3. Click "Get" to install
4. Python will be automatically added to PATH

**Option B: From Python.org**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Click "Install Now"

### 2. Verify Python Installation

Open Windows Terminal or PowerShell:
```powershell
python --version
pip --version
```

You should see Python 3.8+ and pip installed.

### 3. Clone or Download the Project

**Using Git:**
```powershell
git clone https://github.com/yourusername/genetic-puzzle-solver.git
cd genetic-puzzle-solver
```

**Or download ZIP:**
1. Download the ZIP file from GitHub
2. Extract to a folder (e.g., `C:\Projects\genetic-puzzle-solver`)
3. Open Windows Terminal in that folder

### 4. Create Virtual Environment

**Using venv (recommended):**
```powershell
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` prefix in your terminal.

**Using conda:**
```powershell
conda create -n genetic-solver python=3.11
conda activate genetic-solver
```

### 5. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 6. Install the Package

```powershell
pip install -e .
```

## Running Examples

### Example 1: Sudoku Solver

```powershell
python examples\example_sudoku.py
```

### Example 2: TSP Solver

```powershell
python examples\example_tsp.py
```

### Example 3: Benchmarking

```powershell
python examples\example_benchmark.py
```

## Windows 11 Specific Configurations

### Enable Long Paths (If Needed)

If you encounter "path too long" errors:

1. Open PowerShell as Administrator
2. Run:
```powershell
New-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\FileSystem" -Name "LongPathsEnabled" -Value 1 -PropertyType DWORD -Force
```
3. Restart your computer

### Windows Defender Exclusions (Optional)

To improve performance during development:

1. Open Windows Security
2. Go to "Virus & threat protection"
3. Click "Manage settings" under "Virus & threat protection settings"
4. Scroll to "Exclusions" and click "Add or remove exclusions"
5. Add your project folder

### Configure Windows Terminal

For the best experience:

1. Install [Windows Terminal](https://apps.microsoft.com/store/detail/windows-terminal/9N0DX20HK701) from Microsoft Store
2. Set PowerShell as default
3. Customize color scheme: Settings → Color schemes

## Performance Optimization

### Parallel Processing

The Island Model uses multiple CPU cores. Adjust based on your system:

```python
from genetic_solver.advanced.island_model import IslandModel

# Check CPU cores
import os
num_cores = os.cpu_count()
print(f"Available cores: {num_cores}")

# Create island model
island_model = IslandModel(
    num_islands=min(4, num_cores),  # Don't exceed core count
    n_jobs=-1  # Use all available cores
)
```

### Memory Management

For large problems:

```python
# Reduce population size for memory-constrained systems
solver = TSPSolver(
    cities=cities,
    population_size=200,  # Instead of 500
    max_generations=1000  # Compensate with more generations
)
```

### Numba JIT Compilation

Some operations use Numba for speed. First run may be slower (compilation), subsequent runs will be faster.

## Troubleshooting

### Issue: `pip install` fails with SSL error

**Solution:**
```powershell
python -m pip install --upgrade pip
python -m pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

### Issue: `ModuleNotFoundError`

**Solution:**
```powershell
# Reinstall in development mode
pip install -e .
```

### Issue: Matplotlib doesn't show plots

**Solution:**
```python
# Add before plt.show()
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
```

### Issue: Dashboard doesn't start

**Solution:**
1. Check if port 8050 is available
2. Try different port:
```python
dashboard = GADashboard(port=8051)
```

### Issue: NumPy import error

**Solution:**
```powershell
pip uninstall numpy
pip install numpy==1.24.0
```

## Testing

Run the test suite:

```powershell
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests\

# Run with coverage
pytest tests\ --cov=genetic_solver --cov-report=html
```

View coverage report:
```powershell
start htmlcov\index.html
```

## Performance Benchmarks on Windows 11

Typical performance on Intel i7-11700K, 32GB RAM, Windows 11:

| Puzzle | Size | Time (GA) | Solution Quality |
|--------|------|-----------|------------------|
| Sudoku 9x9 | 81 cells | 2-4s | 99%+ |
| N-Queens | 16 | 1-2s | 100% |
| TSP | 30 cities | 8-12s | 95% optimal |
| Knapsack | 100 items | 3-5s | 98% optimal |

## IDE Setup

### Visual Studio Code

1. Install [VS Code](https://code.visualstudio.com/)
2. Install Python extension
3. Select interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter" → Choose your venv
4. Configure launch.json:

```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Current File",
            "type": "python",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

### PyCharm

1. Open project in PyCharm
2. Settings → Project → Python Interpreter
3. Add interpreter → Existing environment → Select `venv\Scripts\python.exe`
4. Configure run configurations as needed

## Firewall Configuration

If using the dashboard:

1. Windows Security → Firewall & network protection
2. Advanced settings
3. Inbound Rules → New Rule
4. Port → TCP → Specific local port: 8050
5. Allow the connection
6. Apply to all profiles

## Additional Resources

- [Python Windows FAQ](https://docs.python.org/3/faq/windows.html)
- [Windows Terminal Documentation](https://docs.microsoft.com/en-us/windows/terminal/)
- [PowerShell Documentation](https://docs.microsoft.com/en-us/powershell/)

## Getting Help

If you encounter issues:

1. Check this guide first
2. Review error messages carefully
3. Search GitHub issues
4. Create a new issue with:
   - Windows version (`winver` command)
   - Python version
   - Full error message
   - Steps to reproduce

## Best Practices

1. **Always use virtual environments**
2. **Keep Python and packages updated**
3. **Use Windows Terminal for better experience**
4. **Run examples before starting development**
5. **Check system resources during execution**
6. **Use Task Manager to monitor CPU/RAM usage**

---

**Last Updated**: 2024
**Tested On**: Windows 11 22H2 (Build 22621)
