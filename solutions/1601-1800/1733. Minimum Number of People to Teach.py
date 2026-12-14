from collections import Counter
from typing import List

class Solution:
    def minimumTeachings(self, n: int, languages: List[List[int]], friendships: List[List[int]]) -> int:
        known = [set(row) for row in languages]
        needed = set()
        for u, v in friendships:
            if known[u - 1].isdisjoint(known[v - 1]):
                needed.update((u - 1, v - 1))
        counts = Counter(lang for person in needed for lang in known[person])
        return len(needed) - max(counts.values(), default=0)
