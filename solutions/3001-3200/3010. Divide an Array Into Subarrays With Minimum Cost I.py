from heapq import nsmallest
from itertools import islice
from typing import List


class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        return nums[0] + sum(nsmallest(2, islice(nums, 1, None)))
