from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        i = nums.index(0)
        if all(x == (j-i)%n for j, x in enumerate(nums)):
            return min(i, n-i+2)
        if all(x == (i-j)%n for j, x in enumerate(nums)):
            return 1+min(i+1, n-1-i)
        return -1
