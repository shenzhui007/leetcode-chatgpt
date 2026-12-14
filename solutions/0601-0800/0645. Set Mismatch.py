from typing import List

class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        seen = set()
        duplicate = 0
        for x in nums:
            if x in seen:
                duplicate = x
            seen.add(x)
        n = len(nums)
        return [duplicate, n*(n+1)//2 - sum(seen)]
