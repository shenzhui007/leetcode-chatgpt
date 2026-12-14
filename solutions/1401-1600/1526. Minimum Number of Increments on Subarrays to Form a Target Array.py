from typing import List

class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        previous = operations = 0
        for value in target:
            operations += max(0, value - previous)
            previous = value
        return operations
