from bisect import bisect_left, bisect_right
from typing import List


class Solution:
    def minLengthAfterRemovals(self, nums: List[int]) -> int:
        n = len(nums)
        middle = nums[n // 2]
        count = bisect_right(nums, middle) - bisect_left(nums, middle)
        return max(n % 2, 2 * count - n)
