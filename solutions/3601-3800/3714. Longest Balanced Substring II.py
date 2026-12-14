class Solution:
    def longestBalanced(self, s: str) -> int:
        ans = 0
        for group in ("a", "b", "c", "ab", "bc", "ac", "abc"):
            first = {(0, 0): 0}
            x = y = 0
            for i, c in enumerate(s, 1):
                if c not in group:
                    x = y = 0
                    first = {(0, 0): i}
                    continue
                if len(group) >= 2:
                    x += (c == group[0])-(c == group[1])
                if len(group) == 3:
                    y += (c == "a")-(c == "c")
                ans = max(ans, i-first.setdefault((x, y), i))
        return ans
