class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        total = 0
        for value in range(low, high + 1):
            digits = str(value)
            half, odd = divmod(len(digits), 2)
            if not odd and sum(map(int, digits[:half])) == sum(map(int, digits[half:])):
                total += 1
        return total
