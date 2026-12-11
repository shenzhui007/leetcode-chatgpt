from typing import List

class Solution:
    def countPartitions(self, nums: List[int], k: int) -> int:
        if sum(nums) < 2 * k:
            return 0

        mod = 10**9 + 7
        ways = [1] + [0] * (k - 1)
        for value in nums:
            for total in range(k - 1, value - 1, -1):
                ways[total] = (ways[total] + ways[total - value]) % mod
        return (pow(2, len(nums), mod) - 2 * sum(ways)) % mod
