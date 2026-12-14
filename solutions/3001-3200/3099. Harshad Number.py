class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        total = sum(map(int, str(x)))
        return total if x % total == 0 else -1
