from collections import Counter
from typing import List

class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        even = Counter(nums[::2]).most_common(2)
        odd = Counter(nums[1::2]).most_common(2)
        for candidates in (even, odd):
            while len(candidates) < 2:
                candidates.append((object(), 0))

        retained = max(a_count + b_count for a, a_count in even
                       for b, b_count in odd if a != b)
        return len(nums) - retained
