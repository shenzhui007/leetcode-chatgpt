from typing import List


class Solution:
    def maxProductPair(self, nums: List[int], target: int) -> List[int]:
        pos = {x: i for i, x in enumerate(nums)}
        best = float("-inf")
        ans = [-1, -1]
        for i, x in enumerate(nums):
            y = target - x
            if y < x and y in pos and x * y > best:
                best = x * y
                ans = [i, pos[y]]
        return ans
