from typing import List


class Solution:
    def maximumMedianSum(self, nums: List[int]) -> int:
        a = sorted(nums)
        return sum(a[len(a)//3::2])
