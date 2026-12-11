from typing import List
import heapq

class Solution:
    def minStoneSum(self, piles: List[int], k: int) -> int:
        heap = [-p for p in piles]
        heapq.heapify(heap)
        total = sum(piles)
        for _ in range(k):
            p = -heap[0]
            removed = p//2
            if not removed:
                break
            total -= removed
            heapq.heapreplace(heap, -(p-removed))
        return total
