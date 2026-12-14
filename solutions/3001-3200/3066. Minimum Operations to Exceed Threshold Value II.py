from heapq import heapify, heappop, heapreplace
from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        heap = nums.copy()
        heapify(heap)
        while heap[0] < k:
            first = heappop(heap)
            heapreplace(heap, 2 * first + heap[0])
        return len(nums) - len(heap)
