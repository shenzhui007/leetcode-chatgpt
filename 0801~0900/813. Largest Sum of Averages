from typing import List


class Solution:
    def largestSumOfAverages(self, nums: List[int], k: int) -> float:
        n = len(nums)
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)

        # dp[i]: best score for the first i elements with the current
        # number of groups. All values are positive, so using k is optimal.
        dp = [float("-inf")] + [prefix[i] / i for i in range(1, n + 1)]
        for groups in range(2, k + 1):
            next_dp = [float("-inf")] * (n + 1)
            for i in range(groups, n + 1):
                next_dp[i] = max(
                    dp[j] + (prefix[i] - prefix[j]) / (i - j)
                    for j in range(groups - 1, i)
                )
            dp = next_dp
        return dp[n]
