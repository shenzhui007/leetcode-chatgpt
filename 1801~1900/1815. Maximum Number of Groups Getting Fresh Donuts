from collections import Counter
from functools import cache
from typing import List

class Solution:
    def maxHappyGroups(self, batchSize: int, groups: List[int]) -> int:
        counts = Counter(group % batchSize for group in groups)
        best = counts.pop(0, 0)
        for r in range(1, (batchSize + 1) // 2):
            pair = min(counts[r], counts[batchSize - r])
            best += pair
            counts[r] -= pair
            counts[batchSize - r] -= pair
        if batchSize % 2 == 0:
            best += counts[batchSize // 2] // 2
            counts[batchSize // 2] %= 2
        values = tuple(r for r in range(1, batchSize) if counts[r])

        @cache
        def search(state, remainder):
            answer = 0
            for i, count in enumerate(state):
                if not count:
                    continue
                next_state = state[:i] + (count - 1,) + state[i + 1:]
                answer = max(answer, (remainder == 0) +
                             search(next_state, (remainder + values[i]) % batchSize))
            return answer

        return best + search(tuple(counts[r] for r in values), 0)
