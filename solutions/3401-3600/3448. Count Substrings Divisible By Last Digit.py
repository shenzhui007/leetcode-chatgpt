class Solution:
    def countSubstrings(self, s: str) -> int:
        ans = 0
        for d in range(1, 10):
            dp = [0]*d
            for x in map(int, s):
                nxt = [0]*d
                nxt[x%d] = 1
                for r, count in enumerate(dp):
                    nxt[(10*r+x)%d] += count
                dp = nxt
                if x == d:
                    ans += dp[0]
        return ans
