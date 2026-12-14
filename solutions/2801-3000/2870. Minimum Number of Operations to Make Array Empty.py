from collections import Counter
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        operations = 0
        for count in Counter(nums).values():
            if count == 1:
                return -1
            operations += (count + 2) // 3
        return operations
