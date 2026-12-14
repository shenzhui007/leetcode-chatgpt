from typing import List


class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: List[int]) -> int:
        costs = dict(zip(chars, vals))
        current = best = 0
        for ch in s:
            value = costs.get(ch, ord(ch) - ord("a") + 1)
            current = max(0, current + value)
            best = max(best, current)
        return best
