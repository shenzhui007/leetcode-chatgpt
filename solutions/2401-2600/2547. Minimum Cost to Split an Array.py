from typing import List


class Solution:
    def minCost(self, nums: List[int], k: int) -> int:
        n = len(nums)
        dp = [0] * (n + 1)
        for end in range(1, n + 1):
            counts = [0] * n
            best = dp[end - 1] + k
            cost = k
            for start in range(end - 1, -1, -1):
                value = nums[start]
                counts[value] += 1
                if counts[value] == 2:
                    cost += 2
                elif counts[value] > 2:
                    cost += 1
                # Extending the last segment can never reduce its own cost.
                if cost >= best:
                    break
                best = min(best, dp[start] + cost)
            dp[end] = best
        return dp[n]
