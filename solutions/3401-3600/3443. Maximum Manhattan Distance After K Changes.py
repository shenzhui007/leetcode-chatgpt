class Solution:
    def maxDistance(self, s: str, k: int) -> int:
        x = y = ans = 0
        for i, c in enumerate(s, 1):
            x += (c == "E") - (c == "W")
            y += (c == "N") - (c == "S")
            ans = max(ans, min(i, abs(x)+abs(y)+2*k))
        return ans
