from typing import List


class Solution:
    def maxSubarrays(self, n: int, conflictingPairs: List[List[int]]) -> int:
        ends = [[] for _ in range(n+1)]
        for x, y in conflictingPairs:
            ends[max(x, y)].append(min(x, y))
        bonus = [0]*(n+1)
        first = second = ans = 0
        for r in range(1, n+1):
            for l in ends[r]:
                if l > first:
                    second, first = first, l
                elif l > second:
                    second = l
            ans += r-first
            bonus[first] += first-second
        return ans + max(bonus)
