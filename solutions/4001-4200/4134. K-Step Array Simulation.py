from typing import List


class Solution:
    def simulateArray(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        for _ in range(k):
            nums = [x + (i > 0 and x > nums[i - 1]) - (i + 1 < n and x <= nums[i + 1])
                    for i, x in enumerate(nums)]
        return nums
