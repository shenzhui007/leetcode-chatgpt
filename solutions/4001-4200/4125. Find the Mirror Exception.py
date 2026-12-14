from typing import List


class Solution:
    def findMirrorException(self, nums: List[int]) -> int:
        values = set(nums)
        return next((x for x in values if int(str(x)[::-1]) not in values), -1)
