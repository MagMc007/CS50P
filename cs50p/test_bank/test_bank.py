from bank import value


def test_hello():
    assert value("Hello") == 0


def test_hello_kramer():
    assert value("Hello, Kramer") == 0


def test_hey():
    assert value("Hey, Billy") == 20


def test_wassup():
    assert value("Wassup") == 100
