import pytest

from calculator import add, subtract, multiply, divide, power, calculate


def test_add() -> None:
    assert add(2, 3) == 5


def test_subtract() -> None:
    assert subtract(10, 4) == 6


def test_multiply() -> None:
    assert multiply(6, 7) == 42


def test_divide() -> None:
    assert divide(8, 2) == 4


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError):
        divide(5, 0)


def test_power() -> None:
    assert power(2, 3) == 8


def test_calculate_invalid_choice() -> None:
    with pytest.raises(ValueError):
        calculate("9", 1, 2)
