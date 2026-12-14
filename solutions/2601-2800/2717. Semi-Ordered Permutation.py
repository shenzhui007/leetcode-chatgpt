from typing import List


class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        n = len(nums)
        first = nums.index(1)
        last = nums.index(n)
        # If 1 crosses n, that swap advances both.
        return first + (n - 1 - last) - int(first > last)
