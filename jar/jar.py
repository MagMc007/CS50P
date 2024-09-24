class Jar:
    def __init__(self, capacity=12):

        self.capacity = capacity
        self._size = 0

        if type(capacity) != int or capacity < 0:
            raise ValueError("Invalid capacity")

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if type(n) != int:
            raise ValueError("Deposit can only be an integer ")

        if n < 0:
            raise ValueError("Deposit cannot be negative")

        if self._size += n > self.capacity:
            raise ValueError("Deposit exceeds jar capacity")

        self.size += n

    def withdraw(self, n):
        if type(n) != int:
            raise ValueError("withdraw can only be an integer")

        if n < 0:
            raise ValueError("Withdaraw cannot be negative")

        if n > self.size:
            raise ValueError("Not that muc cookies left")
        
        self.size -= n


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
