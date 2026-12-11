from heapq import heapify, heapreplace
from typing import List

class Solution:
    def halveArray(self, nums: List[int]) -> int:
        # Before the goal, the largest value remains greater than half the initial average.
        shift = max(nums).bit_length() + 1
        heap = [-(value << shift) for value in nums]
        target = -sum(heap) // 2
        heapify(heap)
        removed = operations = 0
        while removed < target:
            half = heap[0] // 2
            heapreplace(heap, half)
            removed -= half
            operations += 1
        return operations
