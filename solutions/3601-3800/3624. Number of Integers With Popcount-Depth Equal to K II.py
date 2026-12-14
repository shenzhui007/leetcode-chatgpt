from typing import List


class Solution:
    def popcountDepth(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        from sortedcontainers import SortedList
        from collections import defaultdict

        def depth(x):
            d = 0
            while x > 1:
                d += 1
                x = x.bit_count()
            return d

        groups = defaultdict(SortedList)
        depths = list(map(depth, nums))
        for i, d in enumerate(depths):
            groups[d].add(i)
        ans = []
        for q in queries:
            if q[0] == 1:
                _, l, r, k = q
                a = groups[k]
                ans.append(a.bisect_right(r)-a.bisect_left(l))
            else:
                _, i, x = q
                groups[depths[i]].remove(i)
                depths[i] = depth(x)
                groups[depths[i]].add(i)
        return ans
