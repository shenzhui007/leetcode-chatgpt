from bisect import bisect_left
from typing import List

class Solution:
    def minimumMountainRemovals(self, nums: List[int]) -> int:
        def lengths(values):
            tails = []
            result = []
            for value in values:
                index = bisect_left(tails, value)
                if index == len(tails):
                    tails.append(value)
                else:
                    tails[index] = value
                result.append(index + 1)
            return result

        up = lengths(nums)
        down = lengths(reversed(nums))
        longest = max(left + right - 1 for left, right in zip(up, reversed(down))
                      if left > 1 and right > 1)
        return len(nums) - longest
