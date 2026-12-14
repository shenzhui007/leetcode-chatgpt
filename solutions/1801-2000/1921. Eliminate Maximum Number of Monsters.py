from typing import List

class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        arrival = sorted((d + s - 1) // s for d, s in zip(dist, speed))
        for minute, deadline in enumerate(arrival):
            if deadline <= minute:
                return minute
        return len(arrival)
