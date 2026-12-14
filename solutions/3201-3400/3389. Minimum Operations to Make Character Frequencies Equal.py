class Solution:
    def makeStringGood(self, s: str) -> int:
        counts = [s.count(chr(97+i)) for i in range(26)]
        best = len(s)
        for target in range(1, max(counts)+1):
            dp = [0] * 28
            for i in range(25, -1, -1):
                x = counts[i]
                dp[i] = min(x, abs(x-target)) + dp[i+1]
                if i < 25 and counts[i+1] < target:
                    excess = x-target if x >= target else x
                    dp[i] = min(dp[i], max(excess, target-counts[i+1]) + dp[i+2])
            best = min(best, dp[0])
        return best
