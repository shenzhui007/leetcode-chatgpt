class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        from collections import Counter
        counts = Counter(str(n))
        return int(min(counts, key=lambda c: (counts[c], c)))
