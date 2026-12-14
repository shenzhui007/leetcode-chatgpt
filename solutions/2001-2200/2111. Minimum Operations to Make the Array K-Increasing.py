from bisect import bisect_right
from typing import List

class Solution:
    def kIncreasing(self, arr: List[int], k: int) -> int:
        retained = 0
        for first in range(k):
            tails = []
            for i in range(first, len(arr), k):
                value = arr[i]
                position = bisect_right(tails, value)
                if position == len(tails):
                    tails.append(value)
                else:
                    tails[position] = value
            retained += len(tails)
        return len(arr) - retained
