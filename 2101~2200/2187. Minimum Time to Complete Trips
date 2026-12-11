from typing import List

class Solution:
    def minimumTime(self, time: List[int], totalTrips: int) -> int:
        low, high = 1, min(time) * totalTrips
        while low < high:
            elapsed = (low + high) // 2
            if sum(elapsed // duration for duration in time) >= totalTrips:
                high = elapsed
            else:
                low = elapsed + 1
        return low
