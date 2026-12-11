from collections import Counter
from typing import List

class Solution:
    def mostPopularCreator(self, creators: List[str], ids: List[str], views: List[int]) -> List[List[str]]:
        totals = Counter()
        best = {}
        for creator, video, count in zip(creators, ids, views):
            totals[creator] += count
            candidate = (-count, video)
            if creator not in best or candidate < best[creator]:
                best[creator] = candidate
        highest = max(totals.values())
        return [[creator, best[creator][1]] for creator, count in totals.items() if count == highest]
