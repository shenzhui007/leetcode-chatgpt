from heapq import heappop, heappush
from typing import List

class Solution:
    def kSum(self, nums: List[int], k: int) -> int:
        maximum = sum(value for value in nums if value > 0)
        penalties = sorted(map(abs, nums))
        queue = [(0, 0)]
        for _ in range(k - 1):
            loss, i = heappop(queue)
            if i < len(penalties):
                added = loss + penalties[i]
                heappush(queue, (added, i + 1))
                if i > 0:
                    heappush(queue, (added - penalties[i - 1], i + 1))
        return maximum - queue[0][0]
