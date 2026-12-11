from typing import List

class Solution:
    def maxNonOverlapping(self, nums: List[int], target: int) -> int:
        count = total = 0
        seen = {0}
        for value in nums:
            total += value
            if total - target in seen:
                count += 1
                total = 0
                seen = {0}
            else:
                seen.add(total)
        return count
