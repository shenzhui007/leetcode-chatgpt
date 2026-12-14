class Solution:
    def getMaximumGenerated(self, n: int) -> int:
        if n < 2:
            return n
        values = [0, 1] + [0] * (n - 1)
        for i in range(2, n + 1):
            half = i // 2
            values[i] = values[half] + (values[half + 1] if i % 2 else 0)
        return max(values)
