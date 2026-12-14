from typing import List


class Solution:
    def countConsistent(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            low = bits = nums[i]
            for j in range(i, len(nums)):
                low = min(low, nums[j])
                bits &= nums[j]
                ans += low == bits
        return ans
