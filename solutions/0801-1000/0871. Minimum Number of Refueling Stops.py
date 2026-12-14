import heapq
from typing import List


class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: List[List[int]]) -> int:
        reach = startFuel
        stops = i = 0
        fuels = []
        while reach < target:
            while i < len(stations) and stations[i][0] <= reach:
                heapq.heappush(fuels, -stations[i][1])
                i += 1
            if not fuels:
                return -1
            reach -= heapq.heappop(fuels)
            stops += 1
        return stops
