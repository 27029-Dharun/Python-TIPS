"""Sample python file, Needs to be removed after cloning the repository."""

import logging

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


def add(a: int, b: int) -> int:
    """Returns the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    msg = f"Adding 2 and 3: {add(2, 3)}"
    logger.info(msg)
