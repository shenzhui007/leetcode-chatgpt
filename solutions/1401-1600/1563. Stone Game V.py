from bisect import bisect_right
from itertools import accumulate
from typing import List

class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        n = len(stoneValue)
        prefix = [0] + list(accumulate(stoneValue))
        left_best = [[0] * n for _ in range(n)]
        right_best = [[0] * n for _ in range(n)]
        for i, value in enumerate(stoneValue):
            left_best[i][i] = right_best[i][i] = value

        score = 0
        for width in range(2, n + 1):
            for left in range(n - width + 1):
                right = left + width - 1
                midpoint = (prefix[left] + prefix[right + 1]) // 2
                split = bisect_right(prefix, midpoint, left + 1, right + 1) - 1
                score = left_best[left][split - 1] if split > left else 0
                right_start = split + (2 * prefix[split] != prefix[left] + prefix[right + 1])
                if right_start <= right:
                    score = max(score, right_best[right_start][right])
                with_sum = score + prefix[right + 1] - prefix[left]
                left_best[left][right] = max(with_sum, left_best[left][right - 1])
                right_best[left][right] = max(with_sum, right_best[left + 1][right])
        return score
