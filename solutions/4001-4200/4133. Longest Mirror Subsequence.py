from typing import List


class Solution:
    def longestMirrorSubsequence(self, nums: List[int]) -> int:
        n = len(nums)
        def build(a):
            rows = [[1] + [0] * (n // 2)]
            for x in a:
                prev = rows[-1]
                row = prev.copy()
                for j in range(1, len(row)):
                    row[j] |= prev[j - 1] << (x + 20)
                rows.append(row)
            return rows

        left = build(nums)
        right = build(nums[::-1])
        for length in range(n, 0, -1):
            half = length // 2
            for i in range(half, n - length + half + 1):
                if left[i][half] & right[n - i - length % 2][half]:
                    return length
