"""
Logging configuration.

Production standard:
- centralized logging setup
- consistent format
- INFO level by default
"""

import logging


def setup_logging() -> None:
    """
    Configure global logging format and level.
    """
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
