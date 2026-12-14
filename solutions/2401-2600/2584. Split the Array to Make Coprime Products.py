from typing import List


class Solution:
    def findValidSplit(self, nums: List[int]) -> int:
        first = {}
        reach = list(range(len(nums)))

        def factors(x):
            p = 2
            while p * p <= x:
                if x % p == 0:
                    yield p
                    while x % p == 0:
                        x //= p
                p = 3 if p == 2 else p + 2
            if x > 1:
                yield x

        # A prime forbids every split from its first occurrence up to its last.
        for i, x in enumerate(nums):
            for p in factors(x):
                reach[first.setdefault(p, i)] = i

        end = 0
        for i in range(len(nums) - 1):
            end = max(end, reach[i])
            if i == end:
                return i
        return -1
