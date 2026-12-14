class Solution:
    def longestSemiRepetitiveSubstring(self, s: str) -> int:
        left = last_pair = 0
        best = 1
        for right in range(1, len(s)):
            if s[right] == s[right - 1]:
                # Keep the second digit of the previous pair in the window.
                left, last_pair = last_pair, right
            best = max(best, right - left + 1)
        return best
