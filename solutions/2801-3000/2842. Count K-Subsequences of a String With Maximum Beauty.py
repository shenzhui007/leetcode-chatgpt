from collections import Counter
from math import comb, prod


class Solution:
    def countKSubsequencesWithMaxBeauty(self, s: str, k: int) -> int:
        counts = sorted(Counter(s).values(), reverse=True)
        if k > len(counts):
            return 0
        chosen = counts[:k]
        cutoff = chosen[-1]
        ways = comb(counts.count(cutoff), chosen.count(cutoff))
        return ways * prod(chosen) % (10**9 + 7)
