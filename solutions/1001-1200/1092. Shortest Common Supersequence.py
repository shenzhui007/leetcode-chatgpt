class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        m,n = len(str1),len(str2)
        dp = [[0]*(n+1) for _ in range(m+1)]
        for i,a in enumerate(str1,1):
            for j,b in enumerate(str2,1):
                if a == b:
                    dp[i][j] = dp[i-1][j-1]+1
                else:
                    dp[i][j] = max(dp[i-1][j],dp[i][j-1])
        result = []
        i,j = m,n
        while i and j:
            if str1[i-1] == str2[j-1]:
                result.append(str1[i-1])
                i -= 1
                j -= 1
            elif dp[i-1][j] >= dp[i][j-1]:
                result.append(str1[i-1])
                i -= 1
            else:
                result.append(str2[j-1])
                j -= 1
        result.extend(reversed(str1[:i]))
        result.extend(reversed(str2[:j]))
        return "".join(reversed(result))
