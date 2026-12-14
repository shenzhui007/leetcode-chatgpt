from typing import List


class Solution:
    def countOperationsToEmptyArray(self, nums: List[int]) -> int:
        n = len(nums)
        order = sorted(range(n), key=nums.__getitem__)
        operations = n
        for i in range(1, n):
            # Wrapping to an earlier index adds a pass over all remaining items.
            if order[i] < order[i - 1]:
                operations += n - i
        return operations
