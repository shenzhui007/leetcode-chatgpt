from collections import deque
from typing import List

class Solution:
    def maxResult(self, nums: List[int], k: int) -> int:
        score = nums[0]
        recent = deque([(0, score)])
        for i in range(1, len(nums)):
            while recent[0][0] < i - k:
                recent.popleft()
            score = nums[i] + recent[0][1]
            while recent and recent[-1][1] <= score:
                recent.pop()
            recent.append((i, score))
        return score
