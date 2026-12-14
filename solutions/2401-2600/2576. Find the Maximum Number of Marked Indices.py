from typing import List


class Solution:
    def maxNumOfMarkedIndices(self, nums: List[int]) -> int:
        values = sorted(nums)
        pairs = 0
        for j in range((len(values) + 1) // 2, len(values)):
            if 2 * values[pairs] <= values[j]:
                pairs += 1
        return 2 * pairs
