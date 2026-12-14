class Solution:
    def lexSmallest(self, s: str) -> str:
        ans = s
        for i in range(len(s)):
            ans = min(ans, s[:i]+s[i:][::-1], s[i::-1]+s[i+1:])
        return ans
