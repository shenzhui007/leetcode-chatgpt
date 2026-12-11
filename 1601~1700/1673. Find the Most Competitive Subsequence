from typing import List

class Solution:
    def mostCompetitive(self, nums: List[int], k: int) -> List[int]:
        chosen = []
        for i, value in enumerate(nums):
            while chosen and chosen[-1] > value and len(chosen) + len(nums) - i > k:
                chosen.pop()
            if len(chosen) < k:
                chosen.append(value)
        return chosen
