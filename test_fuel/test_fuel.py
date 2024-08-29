from fuel import convert,gauge
import pytest


def test_input():
    assert convert('1/4')==25 and gauge(25)=='25%'
def test_empty():
    assert convert('1/100')==1 and gauge(1)=='E'
def test_fulll():
    assert convert('99/100')==99 and gauge(100)=="F"
def test_zero_division():
    with pytest.raises(ZeroDivisionError)

