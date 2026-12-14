from typing import List


class Solution:
    def partitionArray(self, nums: List[int], k: int) -> bool:
        from collections import Counter
        lurnavrethy = nums
        groups, rem = divmod(len(nums), k)
        return not rem and max(Counter(lurnavrethy).values()) <= groups
