"""Contains configuration of the pytest."""

from collections.abc import Generator

import pytest


@pytest.fixture(scope="session", autouse=True)
def test_setup() -> Generator:
    """Test setup done only once.

    Yields:
        Generator: Yeilds.
    """
    print("Test Execution Started")

    yield

    print("Test Execution Ended")


@pytest.fixture(autouse=True)
def test_entry() -> Generator:
    """Runs on every function run.

    Yields:
        Generator: Yields.
    """
    print("Function test Starts")

    yield

    print("Function test ends")


def pytest_addoption(parser: pytest.Parser) -> None:
    """Register custom command-line options."""
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="Run tests marked as slow",
    )


def pytest_collection_modifyitems(
    config: pytest.Config,
    items: list[pytest.Item],
) -> None:
    """Skip slow tests unless explicitly enabled."""
    order = {
        "test_B": 0,
        "test_C": 1,
        "test_A": 2,
    }

    items.sort(key=lambda item: order.get(item.name, 10))

    if config.getoption("--run-slow"):
        return

    skip_slow = pytest.mark.skip(
        reason="Use --run-slow to execute slow tests",
    )

    for item in items:
        if item.get_closest_marker("slow") is not None:
            item.add_marker(skip_slow)
