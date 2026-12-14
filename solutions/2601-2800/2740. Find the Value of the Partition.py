from typing import List


class Solution:
    def findValueOfPartition(self, nums: List[int]) -> int:
        values = sorted(nums)
        return min(values[i] - values[i - 1] for i in range(1, len(values)))
