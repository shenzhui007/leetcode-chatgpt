from typing import List


class Solution:
    def countSpecialIntegers(self, nums: List[int]) -> int:
        from collections import defaultdict
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)
        return sum(len(p) >= 3 and len({b - a for a, b in zip(p, p[1:])}) == 1
                   for p in pos.values())
