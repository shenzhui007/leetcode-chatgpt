from typing import List

class Solution:
    def specialArray(self, nums: List[int]) -> int:
        values = sorted(nums, reverse=True)
        for count, value in enumerate(values, 1):
            if value >= count and (count == len(values) or values[count] < count):
                return count
        return -1
