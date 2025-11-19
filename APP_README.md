# Genetic Puzzle Solver - Windows 11 Application

## 📦 Complete Production-Ready Windows 11 App

This is a full-featured Windows 11 application for solving optimization puzzles using genetic algorithms.

## 🎯 What's Included

### 1. **Dual Interface**
- **GUI Application** (`genetic-solver-gui.exe`)
  - Modern Windows 11 styled interface
  - Tabbed interface for different puzzle types
  - Real-time progress indicators
  - Settings management
  - Results visualization

- **CLI Application** (`genetic-solver.exe`)
  - Command-line interface for automation
  - Scripting support
  - Batch processing
  - Headless operation

### 2. **Complete Build System**
- **PyInstaller Configuration** (`genetic-solver.spec`)
  - Builds both GUI and CLI executables
  - Optimized for Windows 11
  - Includes all dependencies

- **Build Scripts**
  - `build.bat` - Automated build process
  - `build.ps1` - PowerShell build script
  - `clean.bat` - Clean build artifacts

- **Installer**
  - `installer.iss` - Inno Setup configuration
  - Professional Windows installer
  - Start Menu integration
  - Desktop shortcuts
  - Uninstaller

### 3. **Application Resources**
- **Icons** (`resources/`)
  - Application icon (`.ico`)
  - Multiple sizes for different contexts
  - Splash screen
  - Icon generator script

### 4. **Configuration System**
- **Config Module** (`genetic_solver/config.py`)
  - JSON-based configuration
  - User preferences
  - Default settings
  - Auto-save functionality

- **Logging System** (`genetic_solver/logger.py`)
  - Colored console output
  - File logging with rotation
  - Different log levels
  - Windows-optimized

### 5. **Comprehensive Documentation**
- `USER_GUIDE.md` - Complete user manual
- `BUILD_GUIDE.md` - Build instructions
- `QUICKSTART.md` - 5-minute quick start
- `WINDOWS11_GUIDE.md` - Windows 11 setup
- `README.md` - Project overview

## 🚀 Quick Start

### For Users
1. Run installer: `GeneticPuzzleSolver-1.0.0-Win11-Setup.exe`
2. Launch from Start Menu
3. Start solving puzzles!

### For Developers
```bash
# Build the application
build.bat

# Run GUI
dist\genetic-solver-gui\genetic-solver-gui.exe

# Run CLI
dist\genetic-solver-cli\genetic-solver.exe --help
```

## 📁 Project Structure

```
genetic-puzzle-solver/
├── genetic_solver/           # Main package
│   ├── gui/                  # GUI application
│   │   ├── __init__.py
│   │   └── main_window.py   # Main GUI window
│   ├── cli.py               # CLI application
│   ├── config.py            # Configuration system
│   ├── logger.py            # Logging system
│   ├── core/                # GA framework
│   ├── puzzles/             # Puzzle implementations
│   ├── visualization/       # Plotting and dashboard
│   └── ...
├── resources/               # Application resources
│   ├── app_icon.py         # Icon generator
│   ├── app_icon.ico        # Windows icon
│   └── splash.png          # Splash screen
├── build.bat               # Build script (Batch)
├── build.ps1               # Build script (PowerShell)
├── clean.bat               # Clean script
├── build-installer.bat     # Installer build script
├── genetic-solver.spec     # PyInstaller config
├── installer.iss           # Inno Setup config
├── requirements.txt        # Runtime dependencies
├── build_requirements.txt  # Build dependencies
├── USER_GUIDE.md          # User documentation
├── BUILD_GUIDE.md         # Build documentation
├── QUICKSTART.md          # Quick start guide
├── WINDOWS11_GUIDE.md     # Windows setup guide
├── setup.py               # Package setup
└── README.md              # Main readme
```

## 🛠️ Build Process

### Prerequisites
- Python 3.8+
- pip
- Inno Setup 6 (for installer)

### Build Steps

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r build_requirements.txt
   ```

2. **Generate icons** (if needed)
   ```bash
   python resources\app_icon.py
   ```

3. **Build executables**
   ```bash
   build.bat
   ```

4. **Create installer**
   ```bash
   build-installer.bat
   ```

### Build Output
- `dist/genetic-solver-cli/` - CLI executable folder
- `dist/genetic-solver-gui/` - GUI executable folder
- `installer/GeneticPuzzleSolver-1.0.0-Win11-Setup.exe` - Installer

## 🎨 Features

### GUI Application
- ✅ Modern Windows 11 interface
- ✅ Tabbed interface (Sudoku, N-Queens, TSP, Knapsack, Graph Coloring)
- ✅ Real-time progress bars
- ✅ Results visualization
- ✅ Settings management
- ✅ Load/Save functionality
- ✅ Menu system
- ✅ Status bar
- ✅ Error handling

### CLI Application
- ✅ Full command-line interface
- ✅ Multiple commands (sudoku, nqueens, tsp, knapsack, graph, benchmark)
- ✅ Flexible arguments
- ✅ JSON input/output
- ✅ Colored console output (Windows)
- ✅ Help system
- ✅ Version info

### Configuration
- ✅ JSON-based config
- ✅ User preferences
- ✅ Auto-save settings
- ✅ Default values
- ✅ Section-based organization

### Logging
- ✅ Colored console logs
- ✅ File logging
- ✅ Log rotation
- ✅ Multiple log levels
- ✅ Windows compatibility

### Build System
- ✅ PyInstaller integration
- ✅ Batch scripts
- ✅ PowerShell scripts
- ✅ Inno Setup installer
- ✅ Clean scripts
- ✅ One-click build

## 📊 Application Features

### Puzzle Types
1. **Sudoku** - Classic 9x9 puzzles
2. **N-Queens** - Place queens on chessboard
3. **TSP** - Traveling salesman problem
4. **Knapsack** - 0-1 knapsack optimization
5. **Graph Coloring** - Color graphs optimally

### Algorithms
- Genetic Algorithm with multiple operators
- Tournament, Roulette, Rank-based selection
- Crossover operators (single, two-point, uniform, PMX, OX)
- Mutation operators (swap, scramble, inversion)
- Elitism
- Adaptive parameters

### Visualization
- Fitness evolution plots
- Population diversity charts
- Convergence indicators
- Real-time dashboard (optional)

## 🔧 Configuration

### User Config Location
`C:\Users\<YourName>\.genetic_solver\config.json`

### Example Configuration
```json
{
  "solver": {
    "default_population_size": 500,
    "default_max_generations": 1000
  },
  "performance": {
    "n_jobs": -1
  },
  "ui": {
    "theme": "vista",
    "window_width": 1200,
    "window_height": 800
  }
}
```

## 📝 Documentation

- **USER_GUIDE.md** - Complete user manual (50+ pages)
- **BUILD_GUIDE.md** - Detailed build instructions
- **QUICKSTART.md** - Get started in 5 minutes
- **WINDOWS11_GUIDE.md** - Windows-specific setup
- **API Documentation** - Code documentation in docstrings

## 🐛 Troubleshooting

### Application won't start
- Check Windows version (10 or 11)
- Run as Administrator
- Check antivirus settings

### Build fails
- Verify Python installation
- Check all dependencies installed
- See BUILD_GUIDE.md

### Performance issues
- Reduce population size
- Limit CPU cores
- Close other applications

## 📄 License

MIT License - See LICENSE file

## 👥 Credits

**Author**: Genetic Algorithm Research Team
**Version**: 1.0.0
**Platform**: Windows 11 (compatible with Windows 10)

## 🔗 Links

- GitHub Repository: [Link]
- Documentation: See docs in repository
- Issue Tracker: GitHub Issues
- License: MIT

## ✨ What Makes This Production-Ready

1. **Professional Build**
   - Proper PyInstaller configuration
   - Windows installer (Inno Setup)
   - Application icons and branding

2. **User Experience**
   - Modern GUI with Windows 11 styling
   - Comprehensive CLI
   - Clear error messages
   - Progress indicators

3. **Developer Experience**
   - Easy build process
   - Good documentation
   - Clean code structure
   - Proper logging

4. **Robustness**
   - Error handling
   - Input validation
   - Configuration management
   - Log rotation

5. **Documentation**
   - User guide
   - Build guide
   - Quick start
   - Code comments

6. **Distribution**
   - Professional installer
   - Desktop shortcuts
   - Start Menu integration
   - Uninstaller

---

**This is a complete, production-ready Windows 11 application!** 🎉
