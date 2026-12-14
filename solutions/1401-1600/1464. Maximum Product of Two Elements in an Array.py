from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = second = 0
        for value in nums:
            if value >= largest:
                largest, second = value, largest
            elif value > second:
                second = value
        return (largest - 1) * (second - 1)
