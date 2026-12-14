from typing import List


class Solution:
    def minMergedInteger(self, nums: List[int]) -> int:
        return min(int(str(a) + str(b)) for a, b in zip(nums[::2], nums[1::2]))
