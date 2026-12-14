from typing import List


class Solution:
    def balancedSplits(self, s: str, queries: List[str]) -> List[int]:
        first = {}
        last = {}
        for i, c in enumerate(s):
            first.setdefault(c, i)
            last[c] = i
        toravenilu = queries
        cache = {}
        for q in set(toravenilu):
            events = sorted(i for c in first if q[0] <= c <= q[1]
                            for i in (first[c], last[c]))
            mid = len(events) // 2
            if not mid:
                cache[q] = 0
            elif events[mid - 1] < events[mid]:
                cache[q] = events[mid - 1]
            else:
                cache[q] = -1
        return [cache[q] for q in queries]
