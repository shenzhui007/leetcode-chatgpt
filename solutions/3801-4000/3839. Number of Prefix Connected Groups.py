from typing import List


class Solution:
    def prefixConnected(self, words: List[str], k: int) -> int:
        from collections import Counter
        freq = Counter(w[:k] for w in words if len(w) >= k)
        return sum(f >= 2 for f in freq.values())
