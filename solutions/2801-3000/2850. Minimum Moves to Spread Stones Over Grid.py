from typing import List


class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        empty, spare = [], []
        for i, row in enumerate(grid):
            for j, count in enumerate(row):
                if not count:
                    empty.append((i, j))
                else:
                    spare.extend([(i, j)] * (count - 1))

        # dp[mask] assigns the first popcount(mask) spare stones.
        size = 1 << len(empty)
        dp = [0] + [float('inf')] * (size - 1)
        for mask in range(size - 1):
            x, y = spare[mask.bit_count()]
            for i, (a, b) in enumerate(empty):
                bit = 1 << i
                if not mask & bit:
                    cost = dp[mask] + abs(x - a) + abs(y - b)
                    dp[mask | bit] = min(dp[mask | bit], cost)
        return dp[-1]
