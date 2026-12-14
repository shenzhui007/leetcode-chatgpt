class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1)<len(text2):
            text1,text2 = text2,text1
        dp = [0]*(len(text2)+1)
        for a in text1:
            diagonal = 0
            for j,b in enumerate(text2,1):
                old = dp[j]
                dp[j] = diagonal+1 if a==b else max(dp[j],dp[j-1])
                diagonal = old
        return dp[-1]
