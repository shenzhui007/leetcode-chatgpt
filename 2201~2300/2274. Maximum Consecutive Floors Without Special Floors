from typing import List

class Solution:
    def maxConsecutive(self, bottom: int, top: int, special: List[int]) -> int:
        previous = bottom - 1
        longest = 0
        for floor in sorted(special):
            longest = max(longest, floor - previous - 1)
            previous = floor
        return max(longest, top - previous)
