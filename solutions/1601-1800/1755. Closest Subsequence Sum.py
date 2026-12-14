from bisect import bisect_left
from typing import List

class Solution:
    def minAbsDifference(self, nums: List[int], goal: int) -> int:
        def subset_sums(values):
            sums = [0]
            for value in values:
                sums += [subtotal + value for subtotal in sums]
            return sums

        middle = len(nums) // 2
        left = subset_sums(nums[:middle])
        right = sorted(subset_sums(nums[middle:]))
        best = abs(goal)
        for subtotal in left:
            target = goal - subtotal
            index = bisect_left(right, target)
            if index < len(right):
                best = min(best, right[index] - target)
            if index:
                best = min(best, target - right[index - 1])
            if best == 0:
                return 0
        return best
