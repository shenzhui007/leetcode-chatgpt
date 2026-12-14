from typing import List


class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        land = list(zip(landStartTime, landDuration))
        water = list(zip(waterStartTime, waterDuration))

        def finish(a, b):
            t = min(x+y for x, y in a)
            return min(max(t, x)+y for x, y in b)

        return min(finish(land, water), finish(water, land))
