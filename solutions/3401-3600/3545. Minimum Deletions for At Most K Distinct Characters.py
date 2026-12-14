class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        from collections import Counter
        return sum(sorted(Counter(s).values())[:-k])
