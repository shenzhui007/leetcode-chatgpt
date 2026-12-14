from typing import List


class Solution:
    def findCommonResponse(self, responses: List[List[str]]) -> str:
        from collections import Counter
        counts = Counter(x for day in responses for x in set(day))
        return min(counts, key=lambda x: (-counts[x], x))
