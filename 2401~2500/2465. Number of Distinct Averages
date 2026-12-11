from typing import List

class Solution:
    def distinctAverages(self, nums: List[int]) -> int:
        ordered = sorted(nums)
        return len({ordered[i] + ordered[-i - 1] for i in range(len(ordered) // 2)})
