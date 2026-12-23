"""Contains the test for the data structure."""

import sys

from src.Assignment2.task_3.control_flow import classify_number, factorial
import pytest


@pytest.fixture(scope="session", autouse=True)
def test_setup():
    print("Test Execution Started")

    yield

    print("Test Execution Ended")

@pytest.fixture(autouse=True)
def test_entry():
    print("Function test Starts")

    yield

    print("Function test ends")


def test_classify_number() -> None:
    """Contains the test for classifing the number."""
    assert classify_number(0) == "Zero"
    assert classify_number(-12) == "Negative"
    assert classify_number(23) == "Positive"
    print("test_classify_number ended")

def test_factorial() -> None:
    """Cotains the test for finding the factorial."""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2

    with pytest.raises(ValueError):
        assert factorial(-1)

    print("test_factorial ended")

@pytest.mark.skipif(sys.platform != "win32", reason="Platform dependent test.")
def test_skip() -> None:
    assert factorial(12) == 479001600
    print("test_skip ended")
