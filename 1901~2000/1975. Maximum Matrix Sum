from typing import List

class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        total = negatives = 0
        smallest = float('inf')
        for row in matrix:
            for value in row:
                negatives += value < 0
                smallest = min(smallest,abs(value))
                total += abs(value)
        return total-2*smallest if negatives%2 else total
