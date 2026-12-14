from typing import List


class Solution:
    def minSizeSubarray(self, nums: List[int], target: int) -> int:
        n = len(nums)
        cycles, remainder = divmod(target, sum(nums))
        if remainder == 0:
            return cycles * n

        best = n
        left = total = 0
        for right in range(2 * n):
            total += nums[right % n]
            while total > remainder:
                total -= nums[left % n]
                left += 1
            if total == remainder:
                best = min(best, right - left + 1)
        return cycles * n + best if best < n else -1
