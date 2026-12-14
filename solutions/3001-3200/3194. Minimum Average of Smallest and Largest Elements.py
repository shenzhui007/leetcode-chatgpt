from typing import List


class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        a = sorted(nums)
        return min(a[i] + a[-1-i] for i in range(len(a) // 2)) / 2
