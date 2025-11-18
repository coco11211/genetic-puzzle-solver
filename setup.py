"""Setup script for Genetic Puzzle Solver."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="genetic-puzzle-solver",
    version="1.0.0",
    author="Genetic Algorithm Research Team",
    description="Advanced Genetic Algorithm Puzzle Solver with Multiple Strategies",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: Microsoft :: Windows :: Windows 11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.24.0",
        "scipy>=1.10.0",
        "matplotlib>=3.7.0",
        "plotly>=5.14.0",
        "seaborn>=0.12.0",
        "dash>=2.9.0",
        "dash-bootstrap-components>=1.4.0",
        "joblib>=1.2.0",
        "numba>=0.57.0",
        "pandas>=2.0.0",
        "colorama>=0.4.6",
    ],
    extras_require={
        "dev": [
            "pytest>=7.3.0",
            "pytest-cov>=4.0.0",
            "pytest-benchmark>=4.0.0",
            "mypy>=1.2.0",
            "black>=23.3.0",
            "flake8>=6.0.0",
        ],
        "docs": [
            "sphinx>=6.0.0",
            "sphinx-rtd-theme>=1.2.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "genetic-solver=genetic_solver.cli:main",
        ],
    },
)
