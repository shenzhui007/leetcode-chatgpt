from typing import List


class Solution:
    def findMaxVal(self, n: int, restrictions: List[List[int]], diff: List[int]) -> int:
        a = [float("inf")]*n
        a[0] = 0
        for i, x in restrictions:
            a[i] = min(a[i], x)
        for i, d in enumerate(diff):
            a[i+1] = min(a[i+1], a[i]+d)
        for i in range(n-2, -1, -1):
            a[i] = min(a[i], a[i+1]+diff[i])
        return max(a)
