class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.size = 0
        if not 0 < self.capacity <= 12:
            raise ValueError("Over jar's capacity")


    def __str__(self):
        return "🍪" * self.capacity

    def deposit(self, n):
        return n + self.capacity

    def withdraw(self, n):
        return self.capacity - n

    @property
    def capacity(self):
        return capacity

    @property
    def size(self):
        return self.capacity
