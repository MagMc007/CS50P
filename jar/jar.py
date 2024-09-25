class Jar:
    def __init__(self, capacity=12):
        if type(capacity) != int or capacity < 0:
            raise ValueError("Invalid capacity")

        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if type(n) != int or n < 0 :
            raise ValueError("Deposit can only be a non-negative integer ")

        if self._size + n > self._capacity:
            raise ValueError("Deposit exceeds jar capacity")

        self._size += n

    def withdraw(self, n):
        if type(n) != int or n < 0:
            raise ValueError("Withdraw can only be a non-negative integer")

        if n > self._size:
            raise ValueError("Not that much cookies left")

        self._size -= n


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
