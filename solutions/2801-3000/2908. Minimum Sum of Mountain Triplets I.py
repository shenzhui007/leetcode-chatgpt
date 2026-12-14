from itertools import combinations
from typing import List


class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        return min((a + b + c for a, b, c in combinations(nums, 3) if a < b > c), default=-1)
