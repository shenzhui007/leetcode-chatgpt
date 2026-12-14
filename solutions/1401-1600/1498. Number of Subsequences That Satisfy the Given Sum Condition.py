from typing import List

class Solution:
    def numSubseq(self, nums: List[int], target: int) -> int:
        mod = 10**9 + 7
        values = sorted(nums)
        powers = [1] * len(values)
        for i in range(1, len(values)):
            powers[i] = (2 * powers[i - 1]) % mod

        left, right = 0, len(values) - 1
        count = 0
        while left <= right:
            if values[left] + values[right] <= target:
                count = (count + powers[right - left]) % mod
                left += 1
            else:
                right -= 1
        return count
