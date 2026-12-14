from typing import List


class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        gains = [int("".join(sorted(str(x), reverse=True))) - x for x in nums]
        return sum(nums) + sum(sorted(gains, reverse=True)[:k])
