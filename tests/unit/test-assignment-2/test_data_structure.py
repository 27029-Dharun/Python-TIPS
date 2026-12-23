"""Contains the test for data structures implementation."""

from typing import Generator
from src.Assignment2.task_2.data_structure import filter_primes
import pytest


@pytest.fixture
def number_list() -> Generator:
    yield [1, 34, 17, 5, 8]

def test_filter_primes(number_list):
    assert filter_primes(number_list) == [17, 5]
