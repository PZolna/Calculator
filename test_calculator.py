import pytest
from calculator import Calculator


def test_sum():
    calculator = Calculator(6, 3)
    assert calculator.sum() == 9.0


def test_subtract():
    calculator = Calculator(6, 3)
    assert calculator.subtract() == 3.0


def test_multiply():
    calculator = Calculator(6, 3)
    assert calculator.multiply() == 18.0


def test_divide():
    calculator = Calculator(6, 3)
    assert calculator.divide() == 2.0


def test_divide_by_zero_returns_none():
    calculator = Calculator(6, 0)
    result = calculator.divide()
    assert result is None


def test_float_inputs():
    calculator = Calculator(8.5, 0.5)
    assert calculator.sum() == pytest.approx(9.0)
    assert calculator.subtract() == pytest.approx(8.0)
    assert calculator.multiply() == pytest.approx(4.25)
    assert calculator.divide() == pytest.approx(17.0)
