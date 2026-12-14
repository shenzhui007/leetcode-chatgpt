class Solution:
    def minimumPossibleSum(self, n: int, target: int) -> int:
        small = min(n, target // 2)
        rest = n - small
        total = small * (small + 1) // 2 + rest * (2 * target + rest - 1) // 2
        return total % 1_000_000_007
