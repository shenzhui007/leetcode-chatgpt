class Solution:
    def minimumTime(self, s: str) -> int:
        prefix = 0
        best = len(s)
        for i, char in enumerate(s):
            if char == '1':
                prefix = min(prefix + 2, i + 1)
            best = min(best, prefix + len(s) - i - 1)
        return best
