from typing import List

class Solution:
    def numberOfArrays(self, differences: List[int], lower: int, upper: int) -> int:
        prefix = smallest = largest = 0
        for difference in differences:
            prefix += difference
            smallest = min(smallest, prefix)
            largest = max(largest, prefix)
        return max(0, upper - lower - (largest - smallest) + 1)
