from collections import deque
from typing import List

class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        candidates = deque()
        best = nums[0]
        for index, value in enumerate(nums):
            while candidates and candidates[0][0] < index - k:
                candidates.popleft()
            current = value + (candidates[0][1] if candidates else 0)
            best = max(best, current)
            if current > 0:
                while candidates and candidates[-1][1] <= current:
                    candidates.pop()
                candidates.append((index, current))
        return best
