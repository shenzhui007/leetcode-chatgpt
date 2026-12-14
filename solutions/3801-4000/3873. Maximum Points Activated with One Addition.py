from typing import List


class Solution:
    def maxActivated(self, points: List[List[int]]) -> int:
        from heapq import nlargest
        p = [-1]*len(points)
        seen = {}

        def root(i):
            while p[i] >= 0:
                i = p[i]
            return i

        for i, point in enumerate(points):
            for key in enumerate(point):
                a, b = root(i), root(seen.setdefault(key, i))
                if a != b:
                    if p[a] > p[b]:
                        a, b = b, a
                    p[a] += p[b]
                    p[b] = a
        return 1+sum(nlargest(2, (-x for x in p if x < 0)))
