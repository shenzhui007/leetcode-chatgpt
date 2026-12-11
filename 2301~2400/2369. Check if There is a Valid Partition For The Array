from typing import List

class Solution:
    def validPartition(self, nums: List[int]) -> bool:
        length = len(nums)
        possible = [True] + [False] * length
        for end in range(2, length + 1):
            if possible[end - 2] and nums[end - 2] == nums[end - 1]:
                possible[end] = True
            if end >= 3 and possible[end - 3]:
                a, b, c = nums[end - 3], nums[end - 2], nums[end - 1]
                if a == b == c or a + 1 == b and b + 1 == c:
                    possible[end] = True
        return possible[-1]
