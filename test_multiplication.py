import pytest
from multiplication import multiply


def test_multiply_positive_numbers():
    assert multiply(3, 4) == 12


def test_multiply_negative_numbers():
    assert multiply(-5, -2) == 10


def test_multiply_mixed_signs():
    assert multiply(-3, 6) == -18


def test_multiply_zero():
    assert multiply(7, 0) == 0


def test_multiply_floats():
    assert multiply(2.5, 4.0) == pytest.approx(10.0)
