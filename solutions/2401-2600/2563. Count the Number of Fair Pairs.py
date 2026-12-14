from typing import List


class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        values = sorted(nums)

        def at_most(limit):
            left, right = 0, len(values) - 1
            count = 0
            while left < right:
                if values[left] + values[right] <= limit:
                    count += right - left
                    left += 1
                else:
                    right -= 1
            return count

        return at_most(upper) - at_most(lower - 1)
