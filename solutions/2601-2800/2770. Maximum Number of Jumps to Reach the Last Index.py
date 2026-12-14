from typing import List


class Solution:
    def maximumJumps(self, nums: List[int], target: int) -> int:
        n = len(nums)
        jumps = [0] + [-1] * (n - 1)
        for i in range(n):
            if jumps[i] == -1:
                continue
            for j in range(i + 1, n):
                if abs(nums[j] - nums[i]) <= target:
                    jumps[j] = max(jumps[j], jumps[i] + 1)
        return jumps[-1]
