from typing import List

class Solution:
    def triangularSum(self, nums: List[int]) -> int:
        row = nums[:]
        for width in range(len(row) - 1, 0, -1):
            for i in range(width):
                row[i] = (row[i] + row[i + 1]) % 10
        return row[0]
