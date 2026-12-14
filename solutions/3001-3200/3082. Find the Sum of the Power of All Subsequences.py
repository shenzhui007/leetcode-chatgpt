from typing import List


class Solution:
    def sumOfPower(self, nums: List[int], k: int) -> int:
        mod = 10**9 + 7
        dp = [1] + [0] * k
        for x in nums:
            for total in range(k, -1, -1):
                # Skip x entirely, take it only in the outer sequence, or take it in both.
                take = dp[total - x] if total >= x else 0
                dp[total] = (2 * dp[total] + take) % mod
        return dp[k]
