from typing import List


class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        length = best = 1
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i - 1]
            expected = 1 if length % 2 else -1
            if diff == expected:
                length += 1
            else:
                length = 2 if diff == 1 else 1
            best = max(best, length)
        return best if best > 1 else -1
