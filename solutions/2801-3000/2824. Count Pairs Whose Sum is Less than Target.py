from typing import List


class Solution:
    def countPairs(self, nums: List[int], target: int) -> int:
        values = sorted(nums)
        left, right = 0, len(values) - 1
        pairs = 0
        while left < right:
            if values[left] + values[right] < target:
                pairs += right - left
                left += 1
            else:
                right -= 1
        return pairs
