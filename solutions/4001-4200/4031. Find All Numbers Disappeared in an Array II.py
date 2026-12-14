from typing import List


class Solution:
    def findDisappearedNumbers(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        seen = set(nums)
        ans = []
        start = lower
        for x in range(lower, upper + 2):
            if x in seen or x > upper:
                if start < x:
                    ans.append([start, x - 1])
                start = x + 1
        return ans
