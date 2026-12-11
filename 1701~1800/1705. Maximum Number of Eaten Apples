from heapq import heappop, heappush
from typing import List

class Solution:
    def eatenApples(self, apples: List[int], days: List[int]) -> int:
        batches = []
        day = eaten = 0
        while day < len(apples) or batches:
            if day < len(apples) and apples[day]:
                heappush(batches, (day + days[day], apples[day]))
            while batches and batches[0][0] <= day:
                heappop(batches)
            if batches:
                expires, count = heappop(batches)
                eaten += 1
                if count > 1:
                    heappush(batches, (expires, count - 1))
            day += 1
        return eaten
