# Contributing to Genetic Puzzle Solver

Thank you for your interest in contributing to the Genetic Puzzle Solver! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the best solution for the project
- Accept constructive criticism gracefully

## How to Contribute

### Reporting Bugs

1. Check existing issues to avoid duplicates
2. Use the bug report template
3. Include:
   - OS and Python version
   - Steps to reproduce
   - Expected vs actual behavior
   - Error messages/stack traces
   - Minimal reproducible example

### Suggesting Features

1. Check if feature already exists or is planned
2. Create an issue with:
   - Clear description of the feature
   - Use cases
   - Proposed implementation (if any)
   - Benefits to the project

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes**:
   - Follow the code style (PEP 8)
   - Add docstrings to all functions/classes
   - Include type hints where appropriate
4. **Add tests**: Ensure your code is tested
5. **Run tests**: `pytest tests/`
6. **Update documentation** if needed
7. **Commit changes**: Use clear, descriptive commit messages
8. **Push to your fork**: `git push origin feature/your-feature-name`
9. **Create Pull Request**: Provide clear description of changes

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/genetic-puzzle-solver.git
cd genetic-puzzle-solver

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8 mypy
```

## Code Style

### Python Style Guide

- Follow PEP 8
- Use meaningful variable names
- Maximum line length: 100 characters
- Use type hints for function signatures

### Running Code Formatters

```bash
# Format code
black genetic_solver/

# Check style
flake8 genetic_solver/

# Type checking
mypy genetic_solver/
```

### Documentation

- All public functions/classes must have docstrings
- Use Google-style docstrings
- Include examples in docstrings when helpful

Example:
```python
def example_function(param1: int, param2: str) -> bool:
    """
    Brief description of the function.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When something goes wrong

    Example:
        >>> example_function(42, "hello")
        True
    """
    pass
```

## Testing

### Writing Tests

- Place tests in `tests/` directory
- Name test files `test_*.py`
- Name test functions `test_*`
- Aim for >80% code coverage

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=genetic_solver

# Run specific test file
pytest tests/test_core.py

# Run specific test
pytest tests/test_core.py::test_individual_creation
```

## Adding New Puzzle Solvers

To add a new puzzle solver:

1. Create file in `genetic_solver/puzzles/your_puzzle.py`
2. Implement fitness function (inherit from `FitnessFunction`)
3. Implement solver class
4. Add tests in `tests/test_puzzles.py`
5. Add example in `examples/example_your_puzzle.py`
6. Update README.md with new puzzle type
7. Add to `genetic_solver/puzzles/__init__.py`

## Adding New Algorithms

To add a new algorithm/operator:

1. Place in appropriate directory (`selection/`, `operators/`, etc.)
2. Follow existing patterns
3. Add comprehensive tests
4. Document thoroughly
5. Provide usage examples

## Commit Message Guidelines

Follow conventional commits:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Adding/updating tests
- `refactor:` Code refactoring
- `perf:` Performance improvements
- `style:` Code style changes

Examples:
```
feat: add simulated annealing local search
fix: correct mutation rate adaptation
docs: update Windows 11 setup guide
test: add tests for island model
```

## Review Process

1. Automated tests must pass
2. Code review by maintainers
3. Address review feedback
4. Final approval and merge

## Questions?

- Open an issue for questions
- Tag with `question` label
- Provide context for your question

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for contributing to Genetic Puzzle Solver! 🎉
