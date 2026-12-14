from typing import List


class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        ans = 0
        while any(x > y for x, y in zip(nums, nums[1:])):
            i = min(range(len(nums)-1), key=lambda j: nums[j]+nums[j+1])
            nums[i:i+2] = [nums[i]+nums[i+1]]
            ans += 1
        return ans
