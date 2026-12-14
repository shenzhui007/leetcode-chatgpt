from typing import List


class Solution:
    def maxRevenue(self, positions: List[int], revenue: List[int], gap: int, boost: int) -> int:
        from bisect import bisect_left, bisect_right
        n = len(positions)
        left = [0] * (n + 1)
        right = [0] * (n + 1)
        for i, x in enumerate(positions):
            j = bisect_right(positions, x - gap)
            left[i + 1] = max(left[i], left[j] + revenue[i])
        ans = left[n]
        for i in range(n - 1, -1, -1):
            x = positions[i]
            right[i] = max(right[i + 1], revenue[i] + right[bisect_left(positions, x + gap)])
            a = bisect_right(positions, x - 2 * gap)
            b = bisect_left(positions, x + 2 * gap)
            ans = max(ans, left[a] + boost * revenue[i] + right[b])
        return ans
