from typing import List


class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        return sorted(nums, key=lambda x: (int(bin(x)[:1:-1], 2), x))
