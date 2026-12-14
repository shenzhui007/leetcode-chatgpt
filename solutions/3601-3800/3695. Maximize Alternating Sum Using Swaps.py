from typing import List


class Solution:
    def maxAlternatingSum(self, nums: List[int], swaps: List[List[int]]) -> int:
        from collections import defaultdict
        parent = list(range(len(nums)))

        def find(x):
            while x != parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for i, j in swaps:
            parent[find(i)] = find(j)
        groups = defaultdict(list)
        for i, x in enumerate(nums):
            groups[find(i)].append(x)
        for a in groups.values():
            a.sort()
        ans = -sum(nums)
        for i in range(0, len(nums), 2):
            ans += 2*groups[find(i)].pop()
        return ans
