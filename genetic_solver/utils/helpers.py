"""Helper utility functions."""

import numpy as np
import json
from typing import Any, Dict
from pathlib import Path


def set_random_seed(seed: int):
    """
    Set random seed for reproducibility.

    Args:
        seed: Random seed value
    """
    np.random.seed(seed)


def generate_distance_matrix(cities: np.ndarray) -> np.ndarray:
    """
    Generate Euclidean distance matrix from city coordinates.

    Args:
        cities: Nx2 array of (x, y) coordinates

    Returns:
        NxN distance matrix
    """
    n = len(cities)
    dist_matrix = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            if i != j:
                dist = np.sqrt(
                    (cities[i][0] - cities[j][0])**2 +
                    (cities[i][1] - cities[j][1])**2
                )
                dist_matrix[i][j] = dist

    return dist_matrix


def load_sudoku_from_file(filepath: str) -> np.ndarray:
    """
    Load Sudoku puzzle from file.

    Format: 9 lines with 9 digits each (0 for empty cells)

    Args:
        filepath: Path to Sudoku file

    Returns:
        9x9 Sudoku grid
    """
    with open(filepath, 'r') as f:
        lines = f.readlines()

    grid = []
    for line in lines:
        row = [int(c) for c in line.strip() if c.isdigit()]
        if len(row) == 9:
            grid.append(row)

    return np.array(grid)


def save_solution(solution: Any, filepath: str, metadata: Dict = None):
    """
    Save solution to file.

    Args:
        solution: Solution to save
        filepath: Path to save file
        metadata: Optional metadata dictionary
    """
    data = {
        'solution': solution if isinstance(solution, (list, dict)) else str(solution),
        'metadata': metadata or {}
    }

    Path(filepath).parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


def format_time(seconds: float) -> str:
    """
    Format time in human-readable format.

    Args:
        seconds: Time in seconds

    Returns:
        Formatted time string
    """
    if seconds < 1:
        return f"{seconds*1000:.2f}ms"
    elif seconds < 60:
        return f"{seconds:.2f}s"
    else:
        minutes = int(seconds // 60)
        secs = seconds % 60
        return f"{minutes}m {secs:.2f}s"


def calculate_statistics(values: list) -> Dict[str, float]:
    """
    Calculate statistics for a list of values.

    Args:
        values: List of numeric values

    Returns:
        Dictionary with mean, std, min, max
    """
    arr = np.array(values)

    return {
        'mean': float(np.mean(arr)),
        'std': float(np.std(arr)),
        'min': float(np.min(arr)),
        'max': float(np.max(arr)),
        'median': float(np.median(arr))
    }
