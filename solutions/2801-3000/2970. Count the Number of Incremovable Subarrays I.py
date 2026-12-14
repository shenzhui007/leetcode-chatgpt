from typing import List


class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        suffix = [True] * (n + 1)
        for i in range(n - 2, -1, -1):
            suffix[i] = nums[i] < nums[i + 1] and suffix[i + 1]

        total = 0
        for left in range(n):
            if left >= 2 and nums[left - 2] >= nums[left - 1]:
                break
            for right in range(left + 1, n + 1):
                if suffix[right] and (left == 0 or right == n or nums[left - 1] < nums[right]):
                    total += 1
        return total
