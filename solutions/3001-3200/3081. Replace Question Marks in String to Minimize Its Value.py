from collections import Counter
from heapq import heapify, heapreplace
from string import ascii_lowercase


class Solution:
    def minimizeStringValue(self, s: str) -> str:
        counts = Counter(s)
        heap = [(counts[ch], ch) for ch in ascii_lowercase]
        heapify(heap)
        extra = Counter()
        for _ in range(counts["?"]):
            frequency, ch = heap[0]
            extra[ch] += 1
            heapreplace(heap, (frequency + 1, ch))

        replacements = (ch for ch in ascii_lowercase for _ in range(extra[ch]))
        return "".join(next(replacements) if ch == "?" else ch for ch in s)
