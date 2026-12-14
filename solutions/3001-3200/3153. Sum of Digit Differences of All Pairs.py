from typing import List


class Solution:
    def sumDigitDifferences(self, nums: List[int]) -> int:
        counts = [[0] * 10 for _ in str(nums[0])]
        total = 0
        for i, value in enumerate(nums):
            for column in counts:
                value, digit = divmod(value, 10)
                total += i - column[digit]
                column[digit] += 1
        return total
