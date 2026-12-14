from typing import List


class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        from heapq import heappush, heappop
        heap = []
        ans = 0
        for x, c in zip(nums, s):
            heappush(heap, -x)
            if c == "1":
                ans -= heappop(heap)
        return ans
