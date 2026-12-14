from typing import List


class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
        values = sorted(nums)
        groups = []
        for i in range(0, len(values), 3):
            if values[i + 2] - values[i] > k:
                return []
            groups.append(values[i:i + 3])
        return groups
