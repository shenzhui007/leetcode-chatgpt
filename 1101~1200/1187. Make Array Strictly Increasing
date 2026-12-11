from bisect import bisect_right
from typing import List


class Solution:
    def makeArrayIncreasing(self, arr1: List[int], arr2: List[int]) -> int:
        replacements=sorted(set(arr2))
        dp={-1:0}
        for value in arr1:
            nxt={}
            for previous,cost in dp.items():
                if value>previous:
                    nxt[value]=min(nxt.get(value,float("inf")),cost)
                i=bisect_right(replacements,previous)
                if i<len(replacements):
                    candidate=replacements[i]
                    nxt[candidate]=min(nxt.get(candidate,float("inf")),cost+1)
            if not nxt:
                return -1
            dp=nxt
        return min(dp.values())
