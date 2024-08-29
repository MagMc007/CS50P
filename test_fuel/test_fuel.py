from fuel import convert


def test_convert():
    assert convert('1/4')==25
def test_convert_per_zero():
    assert convert('1/0')== raise ZeroDivisionError
def test_convert_greater():
    assert convert('3/2')== raise ValueError

