from typing import List


class Solution:
    def countWays(self, nums: List[int]) -> int:
        values = sorted(nums)
        n = len(values)
        ways = 0
        for size in range(n + 1):
            if size and values[size - 1] >= size:
                continue
            if size < n and values[size] <= size:
                continue
            ways += 1
        return ways
