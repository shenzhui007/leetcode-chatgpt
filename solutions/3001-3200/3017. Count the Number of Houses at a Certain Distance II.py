from itertools import accumulate
from typing import List


class Solution:
    def countOfPairs(self, n: int, x: int, y: int) -> List[int]:
        if x > y:
            x, y = y, x
        if y - x <= 1:
            return [2 * (n - d) for d in range(1, n + 1)]

        left, right = x - 1, n - y
        cycle = y - x + 1
        radius = (cycle - 1) // 2
        delta = [0] * n

        def add(lo, hi, count):
            # Add unordered pairs to each distance in [lo, hi].
            delta[lo - 1] += count
            delta[hi] -= count

        add(1, radius, cycle)
        if cycle % 2 == 0:
            add(cycle // 2, cycle // 2, cycle // 2)

        for length in (left, right):
            for depth in range(1, length + 1):
                # Earlier houses on this tail, its attachment, then the rest of the cycle.
                add(1, depth, 1)
                add(depth + 1, depth + radius, 2)
                if cycle % 2 == 0:
                    opposite = depth + cycle // 2
                    add(opposite, opposite, 1)

        # The shortcut connects the two attachment points in one step.
        for depth in range(1, left + 1):
            add(depth + 2, depth + 1 + right, 1)
        return [2 * pairs for pairs in accumulate(delta)]
