from fuel import convert, gauge


def test_convert():
    assert convert(1/4)==25
def test_convert_per_zero:
    assert convert(1/0)==None
def Test_convert_


