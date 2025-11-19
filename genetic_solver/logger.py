"""Logging configuration for Genetic Puzzle Solver."""

import logging
import os
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler
from typing import Optional
import colorama

# Initialize colorama for Windows
colorama.init()


class ColoredFormatter(logging.Formatter):
    """Colored log formatter for console output."""

    COLORS = {
        'DEBUG': colorama.Fore.CYAN,
        'INFO': colorama.Fore.GREEN,
        'WARNING': colorama.Fore.YELLOW,
        'ERROR': colorama.Fore.RED,
        'CRITICAL': colorama.Fore.RED + colorama.Style.BRIGHT,
    }

    def format(self, record):
        """Format log record with colors."""
        # Save original
        levelname = record.levelname
        msg = record.msg

        # Add color
        if levelname in self.COLORS:
            record.levelname = f"{self.COLORS[levelname]}{levelname}{colorama.Style.RESET_ALL}"
            if isinstance(msg, str):
                record.msg = f"{self.COLORS[levelname]}{msg}{colorama.Style.RESET_ALL}"

        # Format
        result = super().format(record)

        # Restore original
        record.levelname = levelname
        record.msg = msg

        return result


def setup_logging(
    level: str = 'INFO',
    log_file: Optional[str] = None,
    console: bool = True,
    file_logging: bool = True,
    log_format: Optional[str] = None
) -> logging.Logger:
    """Set up logging configuration.

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file
        console: Whether to log to console
        file_logging: Whether to log to file
        log_format: Custom log format string

    Returns:
        Configured logger
    """
    # Get root logger
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, level.upper()))

    # Remove existing handlers
    logger.handlers = []

    # Default format
    if log_format is None:
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

    # Console handler
    if console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(getattr(logging, level.upper()))

        # Use colored formatter for console
        if sys.stdout.isatty():  # Only use colors if output is a terminal
            console_formatter = ColoredFormatter(log_format)
        else:
            console_formatter = logging.Formatter(log_format)

        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)

    # File handler
    if file_logging:
        if log_file is None:
            # Default log file location
            log_dir = Path.home() / '.genetic_solver' / 'logs'
            log_dir.mkdir(parents=True, exist_ok=True)
            log_file = log_dir / 'genetic_solver.log'
        else:
            log_file = Path(log_file)
            log_file.parent.mkdir(parents=True, exist_ok=True)

        # Rotating file handler (max 10MB, keep 5 backups)
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setLevel(getattr(logging, level.upper()))
        file_formatter = logging.Formatter(log_format)
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    return logger


def get_logger(name: str) -> logging.Logger:
    """Get logger with the specified name.

    Args:
        name: Logger name (usually __name__)

    Returns:
        Logger instance
    """
    return logging.getLogger(name)


class LogContext:
    """Context manager for temporary logging configuration."""

    def __init__(self, level: str = 'INFO', **kwargs):
        """Initialize log context.

        Args:
            level: Temporary logging level
            **kwargs: Additional logging configuration
        """
        self.temp_level = level
        self.kwargs = kwargs
        self.original_level = None
        self.logger = logging.getLogger()

    def __enter__(self):
        """Enter context."""
        self.original_level = self.logger.level
        self.logger.setLevel(getattr(logging, self.temp_level.upper()))
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context."""
        if self.original_level is not None:
            self.logger.setLevel(self.original_level)


def log_exception(logger: logging.Logger, message: str = "An error occurred"):
    """Decorator to log exceptions.

    Args:
        logger: Logger instance
        message: Error message prefix
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                logger.exception(f"{message}: {e}")
                raise
        return wrapper
    return decorator


# Set up default logging
def init_default_logging():
    """Initialize default logging configuration."""
    try:
        from genetic_solver.config import get_config
        config = get_config()

        setup_logging(
            level=config.get('logging.level', 'INFO'),
            log_file=config.get('logging.file'),
            console=config.get('logging.console', True),
            file_logging=config.get('logging.file_logging', True),
            log_format=config.get('logging.format')
        )
    except ImportError:
        # Fallback if config not available
        setup_logging()


# Initialize on import
if not logging.getLogger().handlers:
    init_default_logging()
