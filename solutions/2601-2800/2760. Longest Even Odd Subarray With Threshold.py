from typing import List


class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        best = length = 0
        for value in nums:
            if value > threshold:
                length = 0
            elif value % 2 == length % 2:
                length += 1
            else:
                length = int(value % 2 == 0)
            best = max(best, length)
        return best
