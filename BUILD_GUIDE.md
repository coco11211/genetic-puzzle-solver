# Build Guide - Genetic Puzzle Solver for Windows 11

This guide explains how to build the Windows 11 executable and installer from source.

## Prerequisites

### Required Software

1. **Python 3.8+**
   - Download from [python.org](https://www.python.org/downloads/)
   - **Important**: Check "Add Python to PATH" during installation

2. **Git** (optional, for cloning)
   - Download from [git-scm.com](https://git-scm.com/downloads)

3. **Inno Setup 6** (for installer creation)
   - Download from [jrsoftware.org](https://jrsoftware.org/isdl.php)
   - Install to default location: `C:\Program Files (x86)\Inno Setup 6\`

### Python Packages

All required packages are listed in:
- `requirements.txt` - Runtime dependencies
- `build_requirements.txt` - Build-time dependencies

## Build Process

### Step 1: Get the Source Code

#### Option A: Clone Repository
```bash
git clone https://github.com/yourusername/genetic-puzzle-solver.git
cd genetic-puzzle-solver
```

#### Option B: Download ZIP
1. Download source ZIP from GitHub
2. Extract to your preferred location
3. Open Windows Terminal in that directory

### Step 2: Create Application Icons

Run the icon generator:

```bash
python resources\app_icon.py
```

This creates:
- `resources/app_icon.ico` - Main application icon
- `resources/icon_*.png` - Various icon sizes
- `resources/splash.png` - Splash screen

**Note**: Requires Pillow package. Icons are also committed to repository, so this step is optional.

### Step 3: Build Executable

#### Option A: Using Batch Script (Easiest)

Double-click `build.bat` or run in terminal:

```bash
build.bat
```

This script will:
1. Check Python installation
2. Create virtual environment
3. Install all dependencies
4. Generate icons (if needed)
5. Build executables using PyInstaller

#### Option B: Using PowerShell Script

```powershell
.\build.ps1
```

Same functionality as batch script but with better output formatting.

#### Option C: Manual Build

```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
pip install -r build_requirements.txt
pip install -e .

# Generate icons
python resources\app_icon.py

# Build with PyInstaller
pyinstaller genetic-solver.spec --clean --noconfirm
```

### Step 4: Verify Build

After successful build, you should have:

```
dist/
├── genetic-solver-cli/
│   ├── genetic-solver.exe  (CLI executable)
│   └── (dependencies...)
└── genetic-solver-gui/
    ├── genetic-solver-gui.exe  (GUI executable)
    └── (dependencies...)
```

**Test the executables**:

```bash
# Test CLI
dist\genetic-solver-cli\genetic-solver.exe --version

# Test GUI
dist\genetic-solver-gui\genetic-solver-gui.exe
```

### Step 5: Create Installer (Optional)

#### Prerequisites
- Inno Setup 6 installed
- Executables built (Step 3 complete)

#### Build Installer

**Option A: Using Batch Script**

```bash
build-installer.bat
```

**Option B: Manual**

```bash
"C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer.iss
```

The installer will be created at:
```
installer/GeneticPuzzleSolver-1.0.0-Win11-Setup.exe
```

## Build Configuration

### PyInstaller Spec File

The build is configured in `genetic-solver.spec`:

**Key Settings**:
- `hiddenimports`: Python modules to include
- `datas`: Additional files (docs, resources)
- `icon`: Application icon
- `console`: True for CLI, False for GUI
- `upx`: Compression enabled

**Customization**:

Edit `genetic-solver.spec` to:
- Add hidden imports
- Include additional data files
- Change compression settings
- Modify executable names

### Inno Setup Script

Installer configured in `installer.iss`:

**Key Settings**:
- `AppId`: Unique application ID (GUID)
- `AppVersion`: Version number
- `OutputBaseFilename`: Installer filename
- `MinVersion`: Windows version requirement
- `SetupIconFile`: Installer icon

**Customization**:

Edit `installer.iss` to:
- Change installation directory
- Add/remove file associations
- Modify start menu shortcuts
- Add custom install steps

## Advanced Build Options

### Build for Distribution

For production release:

1. **Update Version**:
   - Edit `setup.py`: Change `version`
   - Edit `installer.iss`: Change `MyAppVersion`
   - Edit `genetic_solver/config.py`: Update version

2. **Clean Build**:
   ```bash
   clean.bat
   build.bat
   ```

3. **Test Thoroughly**:
   - Test CLI and GUI
   - Test on clean Windows 11 VM
   - Verify all features work

4. **Create Installer**:
   ```bash
   build-installer.bat
   ```

5. **Sign Executables** (optional):
   ```bash
   signtool sign /f certificate.pfx /p password /t http://timestamp.server dist\genetic-solver-gui\genetic-solver-gui.exe
   ```

### Optimization Options

**Reduce Size**:
- Edit `genetic-solver.spec`:
  - Add excludes: `excludes=['pytest', 'sphinx', 'IPython']`
  - Enable UPX: `upx=True`
  - Use one-file mode: `onefile=True` (slower startup)

**Improve Startup**:
- Use `--onedir` (default, current configuration)
- Disable UPX if on SSD: `upx=False`
- Remove unnecessary dependencies

**Parallel Build**:
PyInstaller doesn't support parallel builds, but you can:
- Build CLI and GUI separately
- Use multiple machines
- Cache builds in CI/CD

## Troubleshooting

### PyInstaller Issues

**Missing Module Error**:
```
ModuleNotFoundError: No module named 'xyz'
```
**Solution**: Add to `hiddenimports` in `genetic-solver.spec`

**Import Error**:
```
ImportError: DLL load failed
```
**Solution**: Check Python version matches build environment

**Large Executable**:
- Enable UPX compression
- Exclude unnecessary packages
- Use virtual environment for clean dependencies

### Build Script Issues

**"Python not found"**:
- Ensure Python in PATH
- Restart terminal after Python installation
- Use full path: `C:\Python39\python.exe`

**"pip install failed"**:
- Update pip: `python -m pip install --upgrade pip`
- Check internet connection
- Use `--trusted-host` flags if SSL errors

**"Permission denied"**:
- Run as Administrator
- Check antivirus isn't blocking
- Close any running instances

### Inno Setup Issues

**"ISCC.exe not found"**:
- Install Inno Setup
- Check installation path in script
- Use full path in command

**"File not found"**:
- Verify dist/ directories exist
- Run build.bat first
- Check paths in installer.iss

**"Access denied"**:
- Run as Administrator
- Close running installers
- Check output directory permissions

## Continuous Integration

### GitHub Actions Example

Create `.github/workflows/build.yml`:

```yaml
name: Build Windows Executable

on:
  push:
    tags:
      - 'v*'

jobs:
  build:
    runs-on: windows-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'

    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install -r build_requirements.txt
        pip install -e .

    - name: Generate icons
      run: python resources/app_icon.py

    - name: Build executable
      run: pyinstaller genetic-solver.spec --clean --noconfirm

    - name: Upload artifacts
      uses: actions/upload-artifact@v3
      with:
        name: windows-executable
        path: dist/
```

## Build Checklist

Before releasing:

- [ ] Update version numbers
- [ ] Clean build: `clean.bat`
- [ ] Fresh build: `build.bat`
- [ ] Test CLI executable
- [ ] Test GUI executable
- [ ] Run on clean Windows 11 VM
- [ ] Test all puzzle types
- [ ] Verify settings persistence
- [ ] Check file associations
- [ ] Create installer
- [ ] Test installer
- [ ] Scan for viruses
- [ ] Sign executables (optional)
- [ ] Create release notes
- [ ] Tag repository
- [ ] Upload to releases

## File Size Reference

Typical build sizes:

| Component | Size |
|-----------|------|
| CLI exe (folder) | ~250 MB |
| GUI exe (folder) | ~260 MB |
| Combined installer | ~150 MB (compressed) |

**Note**: Large size due to Python runtime and scientific libraries (NumPy, SciPy, Matplotlib). This is normal for PyInstaller builds.

## Support

If you encounter build issues:

1. Check this guide
2. Review error messages carefully
3. Check PyInstaller documentation
4. Search GitHub issues
5. Create new issue with:
   - Windows version
   - Python version
   - Full error message
   - Build command used

---

**Happy Building!** 🚀
