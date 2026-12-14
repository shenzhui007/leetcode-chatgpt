from typing import List


class Solution:
    def minEnergy(self, n: int, brightness: int, intervals: List[List[int]]) -> int:
        end = -1
        duration = 0
        for a, b in sorted(intervals):
            duration += max(0, b-max(a, end+1)+1)
            end = max(end, b)
        return duration*((brightness+2)//3)
