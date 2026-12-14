from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count = 0
        for x in nums:
            if x == count % 2:
                count += 1
        return count
