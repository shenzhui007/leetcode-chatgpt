from typing import List

class Solution:
    def trimMean(self, arr: List[int]) -> float:
        trimmed = len(arr) // 20
        values = sorted(arr)
        middle = values[trimmed:len(values) - trimmed]
        return sum(middle) / len(middle)
