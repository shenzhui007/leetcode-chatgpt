from collections import Counter
from typing import List

class Solution:
    def countBadPairs(self, nums: List[int]) -> int:
        seen = Counter()
        answer = 0
        for i, value in enumerate(nums):
            key = value - i
            answer += i - seen[key]
            seen[key] += 1
        return answer
