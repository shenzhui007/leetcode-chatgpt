class Solution:
    def residuePrefixes(self, s: str) -> int:
        seen = set()
        ans = 0
        for i, c in enumerate(s, 1):
            seen.add(c)
            ans += len(seen) == i%3
        return ans
