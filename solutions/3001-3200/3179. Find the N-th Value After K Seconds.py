class Solution:
    def valueAfterKSeconds(self, n: int, k: int) -> int:
        from math import comb
        return comb(n + k - 1, k) % 1_000_000_007
