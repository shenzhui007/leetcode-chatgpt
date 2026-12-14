class Solution:
    def hasSpecialSubstring(self, s: str, k: int) -> bool:
        from itertools import groupby
        return any(sum(1 for _ in group) == k for _, group in groupby(s))
