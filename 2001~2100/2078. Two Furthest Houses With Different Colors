from typing import List

class Solution:
    def maxDistance(self, colors: List[int]) -> int:
        last = len(colors) - 1
        best = 0
        for i, color in enumerate(colors):
            if color != colors[0]:
                best = max(best, i)
            if color != colors[last]:
                best = max(best, last - i)
        return best
