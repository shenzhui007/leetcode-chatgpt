class Solution:
    def maxDifference(self, s: str) -> int:
        from collections import Counter
        freq = Counter(s).values()
        return max(x for x in freq if x%2) - min(x for x in freq if x%2 == 0)
