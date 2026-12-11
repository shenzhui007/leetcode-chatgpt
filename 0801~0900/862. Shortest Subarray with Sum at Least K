from collections import deque
from typing import List


class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        candidates = deque([(0, 0)])
        prefix = 0
        best = len(nums) + 1
        for i, value in enumerate(nums, 1):
            prefix += value
            while candidates and prefix - candidates[0][1] >= k:
                best = min(best, i - candidates.popleft()[0])
            while candidates and candidates[-1][1] >= prefix:
                candidates.pop()
            candidates.append((i, prefix))
        return best if best <= len(nums) else -1
