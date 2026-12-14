class Solution:
    def minRotations(self, n: int, s: str) -> int:
        def dist(a, b):
            d = abs(a - b)
            return min(d, 10 - d)

        prev = total = saving = 0
        last = int(s[-1])
        for c in s:
            x = int(c)
            cost = dist(prev, x)
            total += cost
            saving = max(saving, cost - dist(prev, last))
            prev = x
        return total - saving
