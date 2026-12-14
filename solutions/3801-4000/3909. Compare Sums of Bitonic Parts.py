from typing import List


class Solution:
    def compareBitonicSums(self, nums: List[int]) -> int:
        i = nums.index(max(nums))
        a, b = sum(nums[:i]), sum(nums[i+1:])
        return -1 if a == b else int(b > a)
