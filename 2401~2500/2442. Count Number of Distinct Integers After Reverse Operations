from typing import List

class Solution:
    def countDistinctIntegers(self, nums: List[int]) -> int:
        distinct = set(nums)
        distinct.update(int(str(value)[::-1]) for value in nums)
        return len(distinct)
