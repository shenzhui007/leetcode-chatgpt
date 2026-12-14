class Solution:
    def minOperations(self, s: str) -> int:
        if all(s[i-1] <= s[i] for i in range(1, len(s))):
            return 0
        if len(s) == 2:
            return -1
        lo, hi = min(s), max(s)
        if s[0] == lo or s[-1] == hi:
            return 1
        return 2 if any(s[i] in (lo, hi) for i in range(1, len(s)-1)) else 3
