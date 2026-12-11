from typing import List

class Solution:
    def maximumBags(self, capacity: List[int], rocks: List[int], additionalRocks: int) -> int:
        gaps = sorted(limit - current for limit, current in zip(capacity, rocks))
        filled = 0
        for gap in gaps:
            if gap > additionalRocks:
                break
            additionalRocks -= gap
            filled += 1
        return filled
