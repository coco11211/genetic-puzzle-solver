@echo off
REM Build Windows installer using Inno Setup

echo ========================================
echo Creating Windows Installer
echo ========================================
echo.

REM Check if dist folders exist
if not exist "dist\genetic-solver-gui\" (
    echo ERROR: GUI executable not found!
    echo Please run build.bat first to create executables.
    pause
    exit /b 1
)

if not exist "dist\genetic-solver-cli\" (
    echo ERROR: CLI executable not found!
    echo Please run build.bat first to create executables.
    pause
    exit /b 1
)

REM Check if Inno Setup is installed
set INNO_PATH="C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
if not exist %INNO_PATH% (
    echo.
    echo ERROR: Inno Setup not found!
    echo Please download and install Inno Setup from:
    echo https://jrsoftware.org/isdl.php
    echo.
    echo After installation, run this script again.
    pause
    exit /b 1
)

echo Creating installer with Inno Setup...
%INNO_PATH% installer.iss

if errorlevel 1 (
    echo.
    echo ERROR: Installer creation failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installer created successfully!
echo ========================================
echo.
echo Installer location: installer\GeneticPuzzleSolver-1.0.0-Win11-Setup.exe
echo.

pause
