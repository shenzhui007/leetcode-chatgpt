from typing import List


class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
        previous_max = largest = 0
        bits = -1
        for x in nums:
            if x.bit_count() != bits:
                previous_max = largest
                bits = x.bit_count()
            if x < previous_max:
                return False
            largest = max(largest, x)
        return True
