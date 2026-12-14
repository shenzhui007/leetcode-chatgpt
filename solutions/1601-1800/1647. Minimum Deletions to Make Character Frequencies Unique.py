from collections import Counter

class Solution:
    def minDeletions(self, s: str) -> int:
        limit = len(s)
        removed = 0
        for count in sorted(Counter(s).values(), reverse=True):
            kept = min(count, limit)
            removed += count - kept
            limit = max(0, kept - 1)
        return removed
