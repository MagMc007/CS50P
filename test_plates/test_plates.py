from plates import is_valid


def test_plate1():
    assert is_valid("HELLO") == True
    assert is_valid("CS50") == True


def test_plate2():
    assert is_valid("CS50P") == False


def test_plate3():
    assert is_valid("PI 3.14") == False


def test_plate4():
    assert is_valid("W") == False
    assert is_valid("EVERAFTER") == False


def test_plate5():
    assert is_valid("22") == False


def test_plate6():
    assert is_valid("CS05") == False


def test_plate7():
    assert is_valid("ABC!") == False




