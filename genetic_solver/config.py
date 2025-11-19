"""Configuration management for Genetic Puzzle Solver."""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional
import logging


class Config:
    """Application configuration manager."""

    DEFAULT_CONFIG = {
        'app': {
            'name': 'Genetic Puzzle Solver',
            'version': '1.0.0',
            'author': 'Genetic Algorithm Research Team',
        },
        'solver': {
            'default_population_size': 500,
            'default_max_generations': 1000,
            'default_mutation_rate': 0.01,
            'default_crossover_rate': 0.8,
            'default_elite_size': 10,
            'random_seed': None,  # None means random
        },
        'performance': {
            'n_jobs': -1,  # -1 means use all CPU cores
            'parallel_threshold': 100,  # Population size threshold for parallelization
            'use_numba': True,
            'cache_fitness': True,
        },
        'visualization': {
            'theme': 'plotly',
            'dpi': 100,
            'figure_size': (10, 6),
            'auto_show': True,
            'save_plots': True,
            'plot_dir': 'output/plots',
        },
        'dashboard': {
            'host': '127.0.0.1',
            'port': 8050,
            'debug': False,
            'auto_refresh_interval': 1000,  # milliseconds
        },
        'logging': {
            'level': 'INFO',
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            'file': 'logs/genetic_solver.log',
            'console': True,
            'file_logging': True,
        },
        'output': {
            'save_results': True,
            'output_dir': 'output/results',
            'format': 'json',  # json, csv, txt
            'save_statistics': True,
            'save_plots': True,
        },
        'ui': {
            'theme': 'vista',  # Windows theme
            'font_family': 'Segoe UI',
            'font_size': 10,
            'window_width': 1200,
            'window_height': 800,
        }
    }

    def __init__(self, config_file: Optional[str] = None):
        """Initialize configuration.

        Args:
            config_file: Path to configuration file. If None, uses default location.
        """
        self.config_file = config_file or self._get_default_config_path()
        self.config = self.DEFAULT_CONFIG.copy()
        self.load()

    @staticmethod
    def _get_default_config_path() -> Path:
        """Get default configuration file path."""
        # Use user's home directory for config
        config_dir = Path.home() / '.genetic_solver'
        config_dir.mkdir(exist_ok=True)
        return config_dir / 'config.json'

    def load(self) -> None:
        """Load configuration from file."""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    user_config = json.load(f)
                # Merge with defaults
                self._merge_config(self.config, user_config)
                logging.info(f"Configuration loaded from {self.config_file}")
            except Exception as e:
                logging.warning(f"Failed to load config: {e}. Using defaults.")
        else:
            # Create default config file
            self.save()
            logging.info(f"Created default configuration at {self.config_file}")

    def save(self) -> None:
        """Save configuration to file."""
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)

            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            logging.info(f"Configuration saved to {self.config_file}")
        except Exception as e:
            logging.error(f"Failed to save config: {e}")

    def _merge_config(self, base: Dict, override: Dict) -> None:
        """Recursively merge override config into base config.

        Args:
            base: Base configuration dictionary
            override: Override configuration dictionary
        """
        for key, value in override.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._merge_config(base[key], value)
            else:
                base[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value.

        Args:
            key: Configuration key (supports dot notation, e.g., 'solver.population_size')
            default: Default value if key not found

        Returns:
            Configuration value or default
        """
        keys = key.split('.')
        value = self.config

        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default

        return value

    def set(self, key: str, value: Any) -> None:
        """Set configuration value.

        Args:
            key: Configuration key (supports dot notation)
            value: Value to set
        """
        keys = key.split('.')
        config = self.config

        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value

    def reset(self) -> None:
        """Reset configuration to defaults."""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save()
        logging.info("Configuration reset to defaults")

    def get_section(self, section: str) -> Dict:
        """Get entire configuration section.

        Args:
            section: Section name

        Returns:
            Configuration section dictionary
        """
        return self.config.get(section, {})

    def update_section(self, section: str, values: Dict) -> None:
        """Update configuration section.

        Args:
            section: Section name
            values: Dictionary of values to update
        """
        if section not in self.config:
            self.config[section] = {}

        self.config[section].update(values)


# Global configuration instance
_config_instance: Optional[Config] = None


def get_config() -> Config:
    """Get global configuration instance.

    Returns:
        Configuration instance
    """
    global _config_instance
    if _config_instance is None:
        _config_instance = Config()
    return _config_instance


def set_config(config: Config) -> None:
    """Set global configuration instance.

    Args:
        config: Configuration instance
    """
    global _config_instance
    _config_instance = config
