from typing import List
from collections import Counter

class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        differences = Counter()
        result = 0
        for b in range(len(nums)-3,0,-1):
            c = b+1
            for d in range(c+1,len(nums)):
                differences[nums[d]-nums[c]] += 1
            for a in range(b):
                result += differences[nums[a]+nums[b]]
        return result
