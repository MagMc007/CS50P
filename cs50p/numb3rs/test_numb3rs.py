from numb3rs import validate


def test_numb():
    assert validate("1.2.3.4") == True
    assert validate("233.456.32.3") == False


def test_words():
    assert validate("cat") == False
