class Solution:
    def longestBalanced(self, s: str) -> int:
        ans = 0
        for i in range(len(s)):
            counts = {}
            high = 0
            for j in range(i, len(s)):
                c = s[j]
                counts[c] = counts.get(c, 0)+1
                high = max(high, counts[c])
                if high*len(counts) == j-i+1:
                    ans = max(ans, j-i+1)
        return ans
