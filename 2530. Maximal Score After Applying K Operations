import heapq
from typing import List

class Solution:
    def maxKelements(self, nums: List[int], k: int) -> int:
        max_score = 0
        heap = []
        for num in nums:
            heapq.heappush(heap, (-num, num))

        while k > 0 and heap:
            score, num = heapq.heappop(heap)
            max_score += -score
            num = -(-num // 3)
            heapq.heappush(heap, (-num, num))
            k -= 1

        return max_score
