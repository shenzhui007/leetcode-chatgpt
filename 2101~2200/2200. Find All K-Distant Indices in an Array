from typing import List

class Solution:
    def findKDistantIndices(self, nums: List[int], key: int, k: int) -> List[int]:
        result = []
        next_index = 0
        for i, value in enumerate(nums):
            if value == key:
                start = max(next_index, i - k)
                next_index = min(len(nums), i + k + 1)
                result.extend(range(start, next_index))
        return result
