from typing import List


class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        from heapq import heappop, heappush
        queries.sort()
        ends = []
        delta = [0] * (len(nums)+1)
        active = j = 0
        for i, x in enumerate(nums):
            active += delta[i]
            while j < len(queries) and queries[j][0] <= i:
                heappush(ends, -queries[j][1])
                j += 1
            while active < x:
                if not ends or -ends[0] < i:
                    return -1
                delta[1-heappop(ends)] -= 1
                active += 1
        return len(ends)
