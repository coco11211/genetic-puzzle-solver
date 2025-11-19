@echo off
REM Build script for Genetic Puzzle Solver - Windows 11
REM This script builds the Windows executable using PyInstaller

echo ========================================
echo Genetic Puzzle Solver - Build Script
echo Windows 11 Edition
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ and add it to PATH
    pause
    exit /b 1
)

echo [1/6] Checking Python version...
python --version

echo.
echo [2/6] Creating virtual environment (if needed)...
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo.
echo [3/6] Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo [4/6] Installing dependencies...
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r build_requirements.txt
pip install -e .

echo.
echo [5/6] Creating application icons...
if not exist "resources\app_icon.ico" (
    python resources\app_icon.py
) else (
    echo Icons already exist.
)

echo.
echo [6/6] Building executable with PyInstaller...
pyinstaller genetic-solver.spec --clean --noconfirm

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build completed successfully!
echo ========================================
echo.
echo Executables created:
echo   - dist\genetic-solver-cli\genetic-solver.exe (Command-line)
echo   - dist\genetic-solver-gui\genetic-solver-gui.exe (GUI)
echo.
echo To create an installer, run: build-installer.bat
echo.

pause
