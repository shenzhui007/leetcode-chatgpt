from typing import List


class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        from collections import Counter
        counts = Counter(map(tuple, pick))
        return len({i for (i, color), count in counts.items() if count > i})
