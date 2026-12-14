from heapq import heapify, heapreplace
from math import isqrt
from typing import List


class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        piles = [-size for size in gifts]
        heapify(piles)
        for _ in range(k):
            if piles[0] == -1:
                break
            heapreplace(piles, -isqrt(-piles[0]))
        return -sum(piles)
