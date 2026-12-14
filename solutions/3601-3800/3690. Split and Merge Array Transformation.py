from typing import List


class Solution:
    def minSplitMerge(self, nums1: List[int], nums2: List[int]) -> int:
        from itertools import combinations
        start, goal = tuple(nums1), tuple(nums2)
        cuts = list(combinations(range(len(start)+1), 3))
        q = [start]
        dist = {start: 0}
        for a in q:
            if a == goal:
                return dist[a]
            for i, j, k in cuts:
                b = a[:i]+a[j:k]+a[i:j]+a[k:]
                if b not in dist:
                    dist[b] = dist[a]+1
                    q.append(b)
        return -1
