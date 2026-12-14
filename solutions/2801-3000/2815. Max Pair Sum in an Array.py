from typing import List


class Solution:
    def maxSum(self, nums: List[int]) -> int:
        largest = {}
        best = -1
        for x in nums:
            digit = max(str(x))
            if digit in largest:
                best = max(best, largest[digit] + x)
            largest[digit] = max(x, largest.get(digit, 0))
        return best
