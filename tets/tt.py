from t import calc
import pytest

def main():
    test_calc()
def test_calc(x):
    assert calc(2)==2
    assert calc(4)==16




