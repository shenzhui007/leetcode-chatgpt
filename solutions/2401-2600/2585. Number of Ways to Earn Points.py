from typing import List


class Solution:
    def waysToReachTarget(self, target: int, types: List[List[int]]) -> int:
        mod = 1_000_000_007
        ways = [1] + [0] * target
        for count, marks in types:
            updated = ways.copy()
            limit = (count + 1) * marks
            for score in range(marks, target + 1):
                updated[score] += updated[score - marks]
                if score >= limit:
                    updated[score] -= ways[score - limit]
                updated[score] %= mod
            ways = updated
        return ways[target]
