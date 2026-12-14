from itertools import accumulate
from typing import List


class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        return sum(position == 0 for position in accumulate(nums))
