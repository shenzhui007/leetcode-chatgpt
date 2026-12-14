from typing import List


class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        merged = []
        for a, b in sorted(occupiedIntervals):
            if merged and a <= merged[-1][1]+1:
                merged[-1][1] = max(b, merged[-1][1])
            else:
                merged.append([a, b])
        return [[l, r] for a, b in merged for l, r in ((a, min(b, freeStart-1)), (max(a, freeEnd+1), b)) if l <= r]
