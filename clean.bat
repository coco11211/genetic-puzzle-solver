@echo off
REM Clean build artifacts

echo Cleaning build artifacts...

if exist "build" (
    echo Removing build directory...
    rmdir /s /q build
)

if exist "dist" (
    echo Removing dist directory...
    rmdir /s /q dist
)

if exist "__pycache__" (
    echo Removing __pycache__...
    rmdir /s /q __pycache__
)

for /d /r %%i in (__pycache__) do (
    if exist "%%i" rmdir /s /q "%%i"
)

for /d /r %%i in (*.egg-info) do (
    if exist "%%i" rmdir /s /q "%%i"
)

if exist "*.spec" (
    echo Removing old spec files...
    del /q *.spec 2>nul
)

echo Clean complete!
pause
