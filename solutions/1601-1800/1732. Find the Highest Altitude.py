from typing import List

class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        best = altitude = 0
        for change in gain:
            altitude += change
            best = max(best, altitude)
        return best
