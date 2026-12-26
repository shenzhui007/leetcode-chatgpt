class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        mod = 10**9 + 7
        dp = [0] + [1] * nums[0] + [0] * (101 - nums[0])
        for bound in nums[1:]:
            nxt = [0] * 102
            for x in range(1, bound + 1):
                nxt[x] = (dp[x-1] + dp[x] + dp[x+1]) % mod
            dp = nxt
        return sum(dp) % mod
