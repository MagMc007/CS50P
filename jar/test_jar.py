from jar import Jar
import unittest

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    jar2 = Jar(10)
    assert jar2.capacity == 10





def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(10)
    




def test_withdraw():
    ...
