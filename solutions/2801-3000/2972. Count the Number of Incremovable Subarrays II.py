from typing import List


class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        right = n - 1
        while right > 0 and nums[right - 1] < nums[right]:
            right -= 1

        total = 0
        for left in range(n):
            if left >= 2 and nums[left - 2] >= nums[left - 1]:
                break
            # Remove [left, right). Any later suffix also joins this prefix.
            right = max(right, left + 1)
            while left and right < n and nums[left - 1] >= nums[right]:
                right += 1
            total += n - right + 1
        return total
