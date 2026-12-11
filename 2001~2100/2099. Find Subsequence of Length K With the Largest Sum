from typing import List

class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
        ranked = sorted(range(len(nums)), key=nums.__getitem__, reverse=True)
        return [nums[i] for i in sorted(ranked[:k])]
