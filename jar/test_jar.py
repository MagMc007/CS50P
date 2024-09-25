from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12

    jar2 = Jar(10)
    assert jar2.capacity == 10

    jar3 = Jar()
    assert jar.size == 0







def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5

def test_withdraw():
    jar =Jar()
    jar.size = 10
    jar.withdraw(5)
    assert jar.size == 5
