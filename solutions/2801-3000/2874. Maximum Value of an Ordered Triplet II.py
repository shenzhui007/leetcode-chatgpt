from typing import List


class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        best = difference = largest = 0
        for x in nums:
            # Use x as the final factor before considering it as the middle value.
            best = max(best, difference * x)
            difference = max(difference, largest - x)
            largest = max(largest, x)
        return best
