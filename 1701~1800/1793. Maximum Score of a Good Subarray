from typing import List

class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        left = right = k
        minimum = best = nums[k]
        while left > 0 or right + 1 < len(nums):
            if right + 1 == len(nums) or (left > 0 and nums[left - 1] >= nums[right + 1]):
                left -= 1
                minimum = min(minimum, nums[left])
            else:
                right += 1
                minimum = min(minimum, nums[right])
            best = max(best, minimum * (right - left + 1))
        return best
