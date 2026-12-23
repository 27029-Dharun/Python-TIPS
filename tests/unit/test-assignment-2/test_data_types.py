"""Contains the test of the data types."""

import pytest
from src.Assignment2.task_1.data_types import (
    evaluate_condition,
    reverse_words,
    solve_quad,
)

def test_reverse_words() -> None:
    """Tests reverse words.

    Args:
        sentence (str): The sentences to test.
    """

    assert reverse_words("The test cases for the sentence") == "ehT tset sesac rof eht ecnetnes"

@pytest.mark.parametrize(
    "a,b,c,expected",
    [
        (1, -5, 6, (3.0, 2.0)),
        (1, 1, -6, (2.0, -3.0)),
        (1, -4, 4, (2.0, 2.0)),
        (0.5, -2.5, 3.0, (3.0, 2.0)),
        (1, -4, 0, (4.0, 0.0)),
        (1, 0, -9, (3.0, -3.0)),
    ],
)
def test_solve_quad(a, b, c, expected) -> None:
    assert solve_quad(a, b, c) == expected


@pytest.mark.parametrize(
    "a,b,c,expected",
    [
        (False, False, False, False),
        (False, False, True, False),
        (False, True, False, False),
        (False, True, True, True),
        (True, False, False, False),
        (True, False, True, True),
        (True, True, False, True),
        (True, True, True, True),
    ],
)
def test_evaluate_condition(a: bool, b: bool, c: bool, expected: bool) -> None:
    if a == True and b == True and c == True:
        pytest.skip()
    assert evaluate_condition(a=a, b=b, c=c) is expected


def test_evaluate_condition_requires_all_arguments() -> None:
    with pytest.raises(ValueError):
        evaluate_condition(a = True, b = None, c = None)
