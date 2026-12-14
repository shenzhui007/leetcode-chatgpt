from heapq import heapify, heappop, heappush
from typing import List

class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        left = candidates
        right = max(left, len(costs) - candidates) - 1
        left_heap, right_heap = costs[:left], costs[right + 1:]
        heapify(left_heap)
        heapify(right_heap)
        total = 0
        for _ in range(k):
            if left_heap and (not right_heap or left_heap[0] <= right_heap[0]):
                total += heappop(left_heap)
                if left <= right:
                    heappush(left_heap, costs[left])
                    left += 1
            else:
                total += heappop(right_heap)
                if left <= right:
                    heappush(right_heap, costs[right])
                    right -= 1
        return total
