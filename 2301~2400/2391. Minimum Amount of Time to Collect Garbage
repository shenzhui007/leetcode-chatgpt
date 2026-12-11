from typing import List

class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
        last = {}
        distance = pieces = 0
        for i, load in enumerate(garbage):
            if i:
                distance += travel[i - 1]
            pieces += len(load)
            for material in load:
                last[material] = distance
        return pieces + sum(last.values())
