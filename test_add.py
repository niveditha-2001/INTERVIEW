import pytest

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (3, 4, 7),
    (10, 20, 30)
])
def test_add(a, b, expected):
    assert a + b == expecdted