class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        return k * max(0, max(n, m)-k)
