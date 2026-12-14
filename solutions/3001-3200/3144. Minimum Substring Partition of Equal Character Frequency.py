class Solution:
    def minimumSubstringsInPartition(self, s: str) -> int:
        dp = [0] + [len(s)] * len(s)
        for end in range(1, len(s) + 1):
            counts = {}
            peak = 0
            for start in range(end - 1, -1, -1):
                ch = s[start]
                counts[ch] = counts.get(ch, 0) + 1
                peak = max(peak, counts[ch])
                if peak * len(counts) == end - start:
                    dp[end] = min(dp[end], dp[start] + 1)
        return dp[-1]
