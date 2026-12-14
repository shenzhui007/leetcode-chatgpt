from collections import Counter


class Solution:
    def minimumPushes(self, word: str) -> int:
        counts = sorted(Counter(word).values(), reverse=True)
        return sum((i // 8 + 1) * freq for i, freq in enumerate(counts))
