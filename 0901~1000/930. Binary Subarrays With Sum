from collections import Counter
from typing import List


class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        prefixes = Counter({0: 1})
        total = answer = 0
        for value in nums:
            total += value
            answer += prefixes[total - goal]
            prefixes[total] += 1
        return answer
