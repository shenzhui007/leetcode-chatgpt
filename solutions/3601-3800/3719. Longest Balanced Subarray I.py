from typing import List


class Solution:
    def longestBalanced(self, nums: List[int]) -> int:
        ans = 0
        for i in range(len(nums)):
            seen = set()
            diff = 0
            for j in range(i, len(nums)):
                x = nums[j]
                if x not in seen:
                    seen.add(x)
                    diff += 1 if x%2 else -1
                if diff == 0:
                    ans = max(ans, j-i+1)
        return ans
