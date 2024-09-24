class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self._size = 0

        if not 0 < int(self.capacity) <= 12:
            raise ValueError("Over jar's capacity")

    def __str__(self):
        return "🍪" * self.-size

    def deposit(self, n):
        return n + self._size

    def withdraw(self, n):
        self._size - n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
