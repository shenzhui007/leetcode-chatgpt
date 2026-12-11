from collections import Counter
from typing import List

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        pending = Counter()
        operations = 0
        for value in nums:
            other = k - value
            if pending[other]:
                pending[other] -= 1
                operations += 1
            else:
                pending[value] += 1
        return operations
