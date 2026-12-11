from typing import List

class Solution:
    def countElements(self, nums: List[int]) -> int:
        smallest, largest = min(nums), max(nums)
        return sum(smallest < value < largest for value in nums)
