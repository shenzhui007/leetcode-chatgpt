class Solution:
    def knightDialer(self, n: int) -> int:
        mod = 10**9 + 7
        moves = ((4, 6), (6, 8), (7, 9), (4, 8), (0, 3, 9),
                 (), (0, 1, 7), (2, 6), (1, 3), (2, 4))
        dp = [1] * 10
        for _ in range(n - 1):
            dp = [sum(dp[j] for j in adjacent) % mod for adjacent in moves]
        return sum(dp) % mod
