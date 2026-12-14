from typing import List


class Solution:
    def isArraySpecial(self, nums: List[int], queries: List[List[int]]) -> List[bool]:
        breaks = [0]
        for i in range(1, len(nums)):
            same = nums[i] % 2 == nums[i - 1] % 2
            breaks.append(breaks[-1] + same)
        return [breaks[left] == breaks[right] for left, right in queries]
