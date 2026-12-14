from heapq import heappop, heappush
from typing import List

class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        climbs = []
        for i in range(len(heights) - 1):
            change = heights[i + 1] - heights[i]
            if change <= 0:
                continue
            heappush(climbs, change)
            if len(climbs) > ladders:
                bricks -= heappop(climbs)
                if bricks < 0:
                    return i
        return len(heights) - 1
