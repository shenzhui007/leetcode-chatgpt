from typing import List


class Solution:
    def maximumWidth(self, planks: List[int]) -> int:
        from collections import Counter
        freq = Counter(planks)
        widths = freq.copy()
        for x in freq:
            widths[2*x] += freq[x]//2
            for y in freq:
                if y < x:
                    widths[x+y] += min(freq[x], freq[y])
        return max(widths.values())
