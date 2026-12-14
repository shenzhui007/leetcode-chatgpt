from typing import List


class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        seen = set()
        result = 0
        for x in nums:
            if x in seen:
                result ^= x
            else:
                seen.add(x)
        return result
