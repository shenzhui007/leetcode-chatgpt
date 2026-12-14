from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def rangeSum(self, nums: List[int], n: int, left: int, right: int) -> int:
        heap = [(value, i) for i, value in enumerate(nums)]
        heapify(heap)
        total = 0
        for rank in range(1, right + 1):
            value, end = heappop(heap)
            if rank >= left:
                total += value
            if end + 1 < n:
                heappush(heap, (value + nums[end + 1], end + 1))
        return total % (10**9 + 7)
