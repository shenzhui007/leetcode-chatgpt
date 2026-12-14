from typing import List

class ATM:
    def __init__(self):
        self.denominations = (20, 50, 100, 200, 500)
        self.stock = [0] * len(self.denominations)

    def deposit(self, banknotesCount: List[int]) -> None:
        for i, count in enumerate(banknotesCount):
            self.stock[i] += count

    def withdraw(self, amount: int) -> List[int]:
        take = [0] * len(self.denominations)
        for i in range(len(take) - 1, -1, -1):
            value = self.denominations[i]
            take[i] = min(self.stock[i], amount // value)
            amount -= take[i] * value
        if amount:
            return [-1]
        for i, count in enumerate(take):
            self.stock[i] -= count
        return take
