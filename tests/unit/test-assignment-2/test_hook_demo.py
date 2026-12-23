import pytest

@pytest.mark.slow
def test_large_computation():
    assert sum(range(1000)) > 0
