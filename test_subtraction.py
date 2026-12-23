import pytest
from subtraction import subtract


def test_subtract_positive_numbers():
    assert subtract(10, 4) == 6


def test_subtract_negative_result():
    assert subtract(3, 8) == -5


def test_subtract_negative_numbers():
    assert subtract(-5, -3) == -2


def test_subtract_zero():
    assert subtract(7, 0) == 7


def test_subtract_floats():
    assert subtract(5.5, 2.2) == pytest.approx(3.3)
