from typing import List


class Solution:
    def countDigitOccurrences(self, nums: List[int], digit: int) -> int:
        return sum(str(x).count(str(digit)) for x in nums)
