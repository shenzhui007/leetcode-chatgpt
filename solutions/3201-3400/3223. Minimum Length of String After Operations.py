class Solution:
    def minimumLength(self, s: str) -> int:
        from collections import Counter
        return sum(2 - count % 2 for count in Counter(s).values())
