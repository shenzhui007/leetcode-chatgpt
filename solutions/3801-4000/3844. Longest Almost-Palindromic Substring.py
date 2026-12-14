class Solution:
    def almostPalindromic(self, s: str) -> int:
        n = len(s)
        exact = [True]*n
        almost = [True]*n
        ans = 1
        for i in reversed(range(n)):
            row = [True]*n
            nxt = [True]*n
            for j in range(i+1, n):
                same = s[i] == s[j]
                nxt[j] = (same and almost[j-1]) or exact[j] or row[j-1]
                row[j] = same and exact[j-1]
                if nxt[j]:
                    ans = max(ans, j-i+1)
            exact, almost = row, nxt
        return ans
