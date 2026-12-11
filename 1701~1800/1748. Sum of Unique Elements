from collections import Counter
from typing import List

class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        return sum(value for value, count in Counter(nums).items() if count == 1)
