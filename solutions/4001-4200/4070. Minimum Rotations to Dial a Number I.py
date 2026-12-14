class Solution:
    def minRotations(self, s: str) -> int:
        prev = ans = 0
        for c in s:
            d = abs(int(c) - prev)
            ans += min(d, 10 - d)
            prev = int(c)
        return ans
