class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self._size = 0

        if type(capacity) != int and capacity < 0:
            raise ValueError("Invalid capacity")

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if n > self.capacity or type(n) != int:
            raise ValueError("Over jars capacity")
        self.capacity += n



    def withdraw(self, n):


    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
