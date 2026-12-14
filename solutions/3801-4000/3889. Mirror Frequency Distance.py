class Solution:
    def mirrorFrequency(self, s: str) -> int:
        from collections import Counter
        from string import ascii_lowercase, digits
        c = Counter(s)
        return sum(abs(c[a]-c[b]) for t in (ascii_lowercase, digits) for a, b in zip(t, reversed(t)) if a < b)
