from heapq import heapify, heapreplace
from typing import List

class Solution:
    def maximumProduct(self, nums: List[int], k: int) -> int:
        mod = 10**9 + 7
        heap = nums[:]
        heapify(heap)
        for _ in range(k):
            heapreplace(heap, heap[0] + 1)

        product = 1
        for value in heap:
            product = product * value % mod
        return product
