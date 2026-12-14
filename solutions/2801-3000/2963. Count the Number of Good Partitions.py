from typing import List


class Solution:
    def numberOfGoodPartitions(self, nums: List[int]) -> int:
        last = {x: i for i, x in enumerate(nums)}
        end = cuts = 0
        for i, x in enumerate(nums):
            end = max(end, last[x])
            if i == end and i + 1 < len(nums):
                cuts += 1
        return pow(2, cuts, 10**9 + 7)
