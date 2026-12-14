from typing import List


class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        from collections import defaultdict
        groups = defaultdict(list)
        for i, x in enumerate(nums):
            groups[x].append(i)
        n = len(nums)
        dist = [-1]*n
        for ids in groups.values():
            if len(ids) > 1:
                for j, i in enumerate(ids):
                    dist[i] = min((i-ids[j-1])%n, (ids[(j+1)%len(ids)]-i)%n)
        return [dist[i] for i in queries]
