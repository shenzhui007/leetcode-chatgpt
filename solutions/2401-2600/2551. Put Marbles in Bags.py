from typing import List


class Solution:
    def putMarbles(self, weights: List[int], k: int) -> int:
        # The outer endpoints are fixed. Each cut adds its two neighboring weights.
        cuts = sorted(weights[i] + weights[i + 1] for i in range(len(weights) - 1))
        return sum(cuts[-1 - i] - cuts[i] for i in range(k - 1))
