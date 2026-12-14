from typing import List


class Solution:
    def countOfPairs(self, nums: List[int]) -> int:
        from itertools import accumulate
        dp = [1] * (nums[0] + 1)
        for a, b in zip(nums, nums[1:]):
            prefix = list(accumulate(dp))
            shift = max(0, b - a)
            dp = [0] * shift + [x % 1000000007 for x in prefix[:b + 1 - shift]]
        return sum(dp) % 1000000007
