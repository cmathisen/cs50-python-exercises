class Jar:
    _size = 0

    def __init__(self, capacity=12):
        self.capacity = capacity

    def __str__(self):
        return '🍪' * self.size

    def deposit(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError('Invalid amount given')
        if self.size + n > self.capacity:
            raise ValueError(f'Adding {n} cookies would exceed capacity of {self.capacity}!')
        self.size += n

    def withdraw(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError('Invalid amount given')
        if n > self.size:
            raise ValueError(f'Cannot withdraw {n} cookies, only {self.size} in the jar!')
        self.size -= n

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError('Invalid capacity given')
        self._capacity = capacity

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        if not isinstance(size, int) or size < 0:
            raise ValueError('Invalid size given')
        self._size = size
