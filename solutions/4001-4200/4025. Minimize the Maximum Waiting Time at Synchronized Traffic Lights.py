from typing import List


class Solution:
    def minPenalty(self, period: int, lights: List[int], arrivalTime: List[int]) -> int:
        green = max(lights)
        return max((period - r for t in arrivalTime if (r := t % period) >= green), default=0)
