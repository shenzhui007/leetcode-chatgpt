from collections import Counter
from typing import List


class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        def at_most(limit):
            count = Counter()
            left = result = 0
            for right, value in enumerate(nums):
                count[value] += 1
                while len(count) > limit:
                    old = nums[left]
                    count[old] -= 1
                    if count[old] == 0:
                        del count[old]
                    left += 1
                result += right - left + 1
            return result

        return at_most(k) - at_most(k - 1)
