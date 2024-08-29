from fuel import convert, gauge
import pytest


def test_input():
    assert convert("1/4") == 25 and gauge(25) == "25%"
    assert convert("1/100") == 1 and gauge(1) == "E"
    assert convert("99/100") == 99 and gauge(100) == "F"


def test_value_error():
    with pytest.raises(ValueError):
        convert("a/b")


def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
