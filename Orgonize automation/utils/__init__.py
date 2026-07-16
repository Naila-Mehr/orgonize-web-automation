"""Utilities package."""

from .config import BASE_URL, TEST_DATA, HEADLESS, TIMEOUT
from .logger import setup_logger

__all__ = ["BASE_URL", "TEST_DATA", "HEADLESS", "TIMEOUT", "setup_logger"]
