from typing import List


class Solution:
    def countCompleteDayPairs(self, hours: List[int]) -> int:
        counts = [0] * 24
        pairs = 0
        for h in hours:
            pairs += counts[-h % 24]
            counts[h % 24] += 1
        return pairs
