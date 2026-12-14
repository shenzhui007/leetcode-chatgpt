from collections import Counter


class Solution:
    def minimumDeletions(self, word: str, k: int) -> int:
        counts = Counter(word).values()
        best = len(word)
        for low in counts:
            removed = sum(x if x < low else max(0, x - low - k) for x in counts)
            best = min(best, removed)
        return best
