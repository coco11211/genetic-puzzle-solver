# PowerShell Build Script for Genetic Puzzle Solver - Windows 11
# This script builds the Windows executable using PyInstaller

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Genetic Puzzle Solver - Build Script" -ForegroundColor Cyan
Write-Host "Windows 11 Edition" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[1/6] Checking Python version..." -ForegroundColor Yellow
    Write-Host $pythonVersion -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ and add it to PATH" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "[2/6] Creating virtual environment (if needed)..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    python -m venv venv
    Write-Host "Virtual environment created." -ForegroundColor Green
} else {
    Write-Host "Virtual environment already exists." -ForegroundColor Green
}

Write-Host ""
Write-Host "[3/6] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

Write-Host ""
Write-Host "[4/6] Installing dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r build_requirements.txt
pip install -e .

Write-Host ""
Write-Host "[5/6] Creating application icons..." -ForegroundColor Yellow
if (-not (Test-Path "resources\app_icon.ico")) {
    python resources\app_icon.py
} else {
    Write-Host "Icons already exist." -ForegroundColor Green
}

Write-Host ""
Write-Host "[6/6] Building executable with PyInstaller..." -ForegroundColor Yellow
pyinstaller genetic-solver.spec --clean --noconfirm

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "ERROR: Build failed!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Build completed successfully!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Executables created:" -ForegroundColor Yellow
Write-Host "  - dist\genetic-solver-cli\genetic-solver.exe (Command-line)" -ForegroundColor Green
Write-Host "  - dist\genetic-solver-gui\genetic-solver-gui.exe (GUI)" -ForegroundColor Green
Write-Host ""
Write-Host "To create an installer, run: .\build-installer.ps1" -ForegroundColor Yellow
Write-Host ""

Read-Host "Press Enter to exit"
