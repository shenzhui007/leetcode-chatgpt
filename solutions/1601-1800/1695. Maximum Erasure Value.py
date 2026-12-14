from typing import List

class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        seen = set()
        left = total = best = 0
        for value in nums:
            while value in seen:
                removed = nums[left]
                seen.remove(removed)
                total -= removed
                left += 1
            seen.add(value)
            total += value
            best = max(best, total)
        return best
