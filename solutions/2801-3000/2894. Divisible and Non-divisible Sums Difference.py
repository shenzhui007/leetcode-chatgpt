class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        count = n // m
        return n * (n + 1) // 2 - m * count * (count + 1)
