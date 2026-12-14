from typing import List

class Solution:
    def kLengthApart(self, nums: List[int], k: int) -> bool:
        previous = -k - 1
        for index, value in enumerate(nums):
            if value == 1:
                if index - previous <= k:
                    return False
                previous = index
        return True
