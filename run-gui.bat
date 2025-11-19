@echo off
REM Quick launcher for GUI application

echo Starting Genetic Puzzle Solver GUI...
echo.

REM Check if running from source or executable
if exist "genetic_solver\gui\main_window.py" (
    echo Running from source...
    python -c "from genetic_solver.gui.main_window import main; main()"
) else if exist "genetic-solver-gui.exe" (
    echo Running executable...
    start genetic-solver-gui.exe
) else (
    echo ERROR: Cannot find application!
    echo Please run build.bat first, or ensure you're in the correct directory.
    pause
    exit /b 1
)
