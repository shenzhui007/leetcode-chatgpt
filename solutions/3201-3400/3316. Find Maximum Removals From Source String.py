from typing import List


class Solution:
    def maxRemovals(self, source: str, pattern: str, targetIndices: List[int]) -> int:
        from collections import defaultdict
        positions = defaultdict(list)
        for i in reversed(range(len(pattern))):
            positions[pattern[i]].append(i)
        marked = set(targetIndices)
        dp = [0] + [len(source) + 1] * len(pattern)
        for i, ch in enumerate(source):
            cost = int(i in marked)
            for j in positions[ch]:
                dp[j + 1] = min(dp[j + 1], dp[j] + cost)
        return len(marked) - dp[-1]
