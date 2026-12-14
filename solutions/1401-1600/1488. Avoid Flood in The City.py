from heapq import heappop, heappush
from typing import List

class Solution:
    def avoidFlood(self, rains: List[int]) -> List[int]:
        future = {}
        next_rain = [-1] * len(rains)
        for day in range(len(rains) - 1, -1, -1):
            lake = rains[day]
            if lake:
                next_rain[day] = future.get(lake, -1)
                future[lake] = day

        drying = []
        full = set()
        result = []
        for day, lake in enumerate(rains):
            if lake:
                if lake in full:
                    return []
                full.add(lake)
                result.append(-1)
                if next_rain[day] >= 0:
                    heappush(drying, (next_rain[day], lake))
            elif drying:
                _, chosen = heappop(drying)
                full.remove(chosen)
                result.append(chosen)
            else:
                result.append(1)
        return result
