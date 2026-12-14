from typing import List


class Solution:
    def findValidElements(self, nums: List[int]) -> List[int]:
        from itertools import accumulate
        left = list(accumulate(nums, max, initial=0))
        right = list(accumulate(reversed(nums), max, initial=0))
        return [x for i, x in enumerate(nums) if x > min(left[i], right[-2-i])]
