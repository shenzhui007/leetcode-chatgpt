from collections import defaultdict
from typing import List


class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        positions = defaultdict(list)
        for i, x in enumerate(nums):
            positions[x].append(i)
        result = [0] * len(nums)
        for indices in positions.values():
            left, right = 0, sum(indices)
            for count, i in enumerate(indices):
                right -= i
                result[i] = i * count - left + right - i * (len(indices) - count - 1)
                left += i
        return result
