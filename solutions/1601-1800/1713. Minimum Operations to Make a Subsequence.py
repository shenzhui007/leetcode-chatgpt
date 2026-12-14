from bisect import bisect_left
from typing import List

class Solution:
    def minOperations(self, target: List[int], arr: List[int]) -> int:
        indices = {value: index for index, value in enumerate(target)}
        tails = []
        for value in arr:
            if value not in indices:
                continue
            index = indices[value]
            pos = bisect_left(tails, index)
            if pos == len(tails):
                tails.append(index)
            else:
                tails[pos] = index
        return len(target) - len(tails)
