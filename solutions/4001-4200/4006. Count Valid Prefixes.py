class Solution:
    def countValidPrefixes(self, s: str) -> int:
        ans = diff = 0
        for c in s:
            diff += 1 if c == "1" else -1
            ans += abs(diff) <= 1
        return ans
