from typing import List


class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        from collections import defaultdict
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        return sum(len(p) == 3 and p[0] + p[2] == 2 * p[1] for p in pos.values())
