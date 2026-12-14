from collections import Counter
from typing import List


class Solution:
    def maximizeGreatness(self, nums: List[int]) -> int:
        # Shifting sorted values by the largest frequency beats every nonwrapped item.
        return len(nums) - max(Counter(nums).values())
