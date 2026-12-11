from itertools import accumulate
from typing import List

class Solution:
    def stoneGameVII(self, stones: List[int]) -> int:
        prefix = [0] + list(accumulate(stones))
        best = [0] * len(stones)
        for width in range(2, len(stones) + 1):
            for left in range(len(stones) - width + 1):
                right = left + width - 1
                remove_left = prefix[right + 1] - prefix[left + 1] - best[left + 1]
                remove_right = prefix[right] - prefix[left] - best[left]
                best[left] = max(remove_left, remove_right)
        return best[0]
