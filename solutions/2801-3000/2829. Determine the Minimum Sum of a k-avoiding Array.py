class Solution:
    def minimumSum(self, n: int, k: int) -> int:
        small = min(n, k // 2)
        rest = n - small
        return small * (small + 1) // 2 + rest * (2 * k + rest - 1) // 2
