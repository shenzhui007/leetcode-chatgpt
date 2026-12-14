from collections import Counter
from typing import List

class Solution:
    def unequalTriplets(self, nums: List[int]) -> int:
        seen = answer = 0
        left = len(nums)
        for count in Counter(nums).values():
            left -= count
            answer += seen * count * left
            seen += count
        return answer
