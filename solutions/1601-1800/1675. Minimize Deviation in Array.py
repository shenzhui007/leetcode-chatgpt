from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def minimumDeviation(self, nums: List[int]) -> int:
        values = [value * 2 if value % 2 else value for value in nums]
        smallest = min(values)
        heap = [-value for value in values]
        heapify(heap)
        best = -heap[0] - smallest
        while True:
            largest = -heappop(heap)
            best = min(best, largest - smallest)
            if largest % 2:
                return best
            half = largest // 2
            smallest = min(smallest, half)
            heappush(heap, -half)
