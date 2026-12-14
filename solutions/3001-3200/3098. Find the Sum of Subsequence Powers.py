from itertools import combinations
from typing import List


class Solution:
    def sumOfPowers(self, nums: List[int], k: int) -> int:
        values = sorted(nums)
        gaps = sorted({b - a for a, b in combinations(values, 2) if b > a})
        total = previous = 0
        for gap in gaps:
            # For each last value, find how many earlier values lie far enough away.
            left = 0
            allowed = []
            for x in values:
                while x - values[left] >= gap:
                    left += 1
                allowed.append(left)

            # ways[i] counts valid selections from the first i values.
            ways = list(range(len(values) + 1))
            for _ in range(2, k + 1):
                nxt = [0]
                for count in allowed:
                    nxt.append(nxt[-1] + ways[count])
                ways = nxt
            if not ways[-1]:
                break
            total += (gap - previous) * ways[-1]
            previous = gap
        return total % 1_000_000_007
