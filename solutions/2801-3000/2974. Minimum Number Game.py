from typing import List


class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        result = sorted(nums)
        for i in range(0, len(result), 2):
            result[i], result[i + 1] = result[i + 1], result[i]
        return result
