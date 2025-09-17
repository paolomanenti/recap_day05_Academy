import pytest
from utils_package.calcoli import sottrazione
from utils_package.calcoli import moltiplicazione


def test_multiplication():
    assert 3 * 4 == 12

def test_subtraction():
    assert 5 - 3 == 2

@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 2),
    (10, 4, 6),
    (2.5, 1.0, 1.5)
])

def test_sottrazione(a, b, expected):
    assert sottrazione(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 15),
    (10, 4, 40),
    (2.5, 1.0, 2.5)
])

def test_moltiplicazione(a, b, expected):
    assert moltiplicazione(a, b) == expected