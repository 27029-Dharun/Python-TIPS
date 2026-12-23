import pytest

from src.Assignment2.task_1.data_types import divide

def test_divide():
    with pytest.raises(ZeroDivisionError):
        assert divide(3,0)

@pytest.mark.parametrize(
    "a,b,expected",
    [
        pytest.param(5, 6, 5 / 6, id="5 by 6"),
        (3, 0, ZeroDivisionError),
        (3, 2, 1.5),
    ],
)
def test_divide_with_params(a, b, expected):
    if expected is ZeroDivisionError:
        with pytest.raises(ZeroDivisionError):
            divide(a, b)
    elif a == 5 and b == 6:
        pytest.skip(reason= "Skip test for (5, 6)")
    else:
        assert divide(a, b) == pytest.approx(expected)
