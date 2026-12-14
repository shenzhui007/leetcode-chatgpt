from functools import reduce
from math import gcd
from typing import List

class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        common = reduce(gcd, numsDivide)
        for deleted, value in enumerate(sorted(nums)):
            if common % value == 0:
                return deleted
            if value > common:
                break
        return -1
