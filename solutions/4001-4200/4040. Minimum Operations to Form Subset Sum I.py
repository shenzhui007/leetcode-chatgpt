from typing import List


class Solution:
    def minOperations(self, nums: List[int], sum: int) -> int:
        dp = [0] + [10**9] * sum
        for x in nums:
            prev = dp
            dp = prev.copy()
            for direction in (-1, 1):
                value, cost = x, 0
                while value:
                    if value <= sum:
                        for j in range(value, sum + 1):
                            if prev[j - value] + cost < dp[j]:
                                dp[j] = prev[j - value] + cost
                    if direction == 1:
                        value *= 2
                        if value > sum:
                            break
                    else:
                        value //= 2
                    cost += 1
        return dp[sum] if dp[sum] < 10**9 else -1
