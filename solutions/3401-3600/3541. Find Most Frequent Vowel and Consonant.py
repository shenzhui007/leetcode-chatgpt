class Solution:
    def maxFreqSum(self, s: str) -> int:
        from collections import Counter
        counts = Counter(s)
        return sum(max((v for c, v in counts.items() if (c in "aeiou") == flag), default=0)
                   for flag in (False, True))
