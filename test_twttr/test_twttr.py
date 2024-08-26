from twttr import shorten


def test_formula():
    assert shorten("formula") == "frml"


def test_try():
    assert shorten("try") == "try"


def test_ANBESOCHU():
    assert shorten("ANBESOCHU") == "NBSCH"


def test_number():
    assert shorten("t1e2at3") == "t12t3"


def test_punctuation():
    assert shorten("name.") == "nm."
