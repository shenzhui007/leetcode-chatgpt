class Solution:
    def minimumMaxValue(self, n: int, index: int, value: int) -> int:
        if value == 1:
            return -1
        p = 2
        while p * p <= value and value % p:
            p += 1
        if value % p:
            p = value
        if index and value - p < 2 * index:
            return -1
        right = n - index - 1
        return value + p + 2 * (right - 1) if right else value
