from typing import List


class Solution:
    def sumOfPower(self, nums: List[int]) -> int:
        mod = 10**9 + 7
        total = minima = 0
        for x in sorted(nums):
            # Appending x preserves each old group's minimum. The singleton adds x.
            total = (total + x * x * (minima + x)) % mod
            minima = (2 * minima + x) % mod
        return total
