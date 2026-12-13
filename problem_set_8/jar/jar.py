class Jar:

    def __init__(self, capacity=12):
        self.capacity = int(capacity)
        self.cookies = 0


    def __str__(self):
        return "🍪" * self.cookies


    def deposit(self, n):
        if n > self.capacity:
            raise ValueError("Invalid Number")
        self.capacity = self.capacity - n
        self.cookies = self.cookies + n

    def withdraw(self, n):
        if n > self.cookies:
            raise ValueError("Invalid Number")
        self.capacity = self.capacity + n
        self.cookies = self.cookies - n

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, capacity):
        if capacity < 0:
            raise ValueError("Invalid Number")
        self._capacity = int(capacity)

    @property
    def size(self):
        if not self.cookies == None:
            return self.cookies
        else: return 0

def main():
    jar = Jar()
    print(jar)


if "__name__" == "__main__":
    main()
