class Jar:
    def __init__(self, capacity=12):
        self.capacity = capacity
        self.size = 0

    def __str__(self):
        return "🍪" * self.size

    def deposit(self, n):
        self.size += n

    def withdraw(self, n):
        self.size -= n

    @property
    def capacity(self):
        return (self._capacity)

    @capacity.setter
    def capacity (self, capacity):
        if capacity < 0:
            raise ValueError ("wrong capacity")
        self._capacity = capacity

    @property
    def size(self):
        return (self._size)

    @size.setter
    def size(self, size):
        if size < 0:
            raise ValueError("No cookies")
        if size > self.capacity:
            raise ValueError("No space")
        self._size = size

def main():
    capacity = int(input("Capacity: "))
    deposit = int(input("Deposit: "))
    withdraw = int(input("Withdraw: "))
    cookies = Jar(capacity)
    cookies.deposit(deposit)
    cookies.withdraw(withdraw)
    print(cookies.capacity)
    print(cookies.size)


if __name__ == "__main__":
    main()
