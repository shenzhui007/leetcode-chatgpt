from bisect import bisect_left
from typing import List


class Solution:
    def maximumSumQueries(self, nums1: List[int], nums2: List[int],
                          queries: List[List[int]]) -> List[int]:
        points = sorted(zip(nums1, nums2), reverse=True)
        answers = [-1] * len(queries)
        frontier = []
        i = 0
        for j in sorted(range(len(queries)), key=queries.__getitem__, reverse=True):
            x, y = queries[j]
            while i < len(points) and points[i][0] >= x:
                a, b = points[i]
                i += 1
                # Retain increasing second coordinates and decreasing sums.
                while frontier and frontier[-1][1] <= a + b:
                    frontier.pop()
                if not frontier or frontier[-1][0] < b:
                    frontier.append((b, a + b))
            pos = bisect_left(frontier, (y, -1))
            if pos < len(frontier):
                answers[j] = frontier[pos][1]
        return answers
