from collections import defaultdict
from heapq import heappushpop


class Solution:
    def maximumLength(self, s: str) -> int:
        # Each endpoint supplies one occurrence of every length up to its run length.
        top = defaultdict(lambda: [0, 0, 0])
        run = 0
        for i, ch in enumerate(s):
            run = run + 1 if i and s[i - 1] == ch else 1
            heappushpop(top[ch], run)
        return max(heap[0] for heap in top.values()) or -1
