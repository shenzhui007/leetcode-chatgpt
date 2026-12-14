from typing import List


class Solution:
    def maxArea(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        def scan(rows):
            dp = [0] * (n + 1)
            best = [0] * m
            for i in rows:
                prev, dp = dp, [0] * (n + 1)
                for j, x in enumerate(mat[i], 1):
                    if x:
                        dp[j] = 1 + min(prev[j], prev[j - 1], dp[j - 1])
                best[i] = max(dp)
            return best

        def split(left, right):
            for i in range(1, len(left)):
                left[i] = max(left[i], left[i - 1])
            for i in range(len(right) - 2, -1, -1):
                right[i] = max(right[i], right[i + 1])
            return max(map(min, left, right[1:]), default=0)

        horizontal = split(scan(range(m)), scan(reversed(range(m))))
        mat = list(zip(*mat))
        m, n = n, m
        vertical = split(scan(range(m)), scan(reversed(range(m))))
        return max(horizontal, vertical) ** 2
