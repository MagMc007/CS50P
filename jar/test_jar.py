from jar import Jar
import unittest

def test_init():
    jar = Jar()
    asssert jar.capacity == 12
    




def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.capacity = 10
    jar.deposit(5)
    assert jar.size == 5




def test_withdraw():
    ...
