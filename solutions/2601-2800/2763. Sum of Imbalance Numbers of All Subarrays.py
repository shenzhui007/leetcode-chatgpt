from typing import List


class Solution:
    def sumImbalanceNumbers(self, nums: List[int]) -> int:
        n = len(nums)
        right = [n] * n
        nearest = [n] * (n + 2)
        for i in range(n - 1, -1, -1):
            x = nums[i]
            right[i] = nearest[x + 1]
            nearest[x] = i

        # Count each present x with missing x + 1 at its first occurrence.
        last = [-1] * (n + 2)
        total = 0
        for i, x in enumerate(nums):
            left = max(last[x], last[x + 1])
            total += (i - left) * (right[i] - i)
            last[x] = i
        # The maximum of each subarray contributes no gap.
        return total - n * (n + 1) // 2
