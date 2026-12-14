from typing import List


class Solution:
    def findPrefixScore(self, nums: List[int]) -> List[int]:
        scores = []
        largest = nums[0]
        total = 0
        for value in nums:
            largest = max(largest, value)
            total += value + largest
            scores.append(total)
        return scores
