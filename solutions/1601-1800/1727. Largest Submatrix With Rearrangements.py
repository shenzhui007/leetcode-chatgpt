from typing import List

class Solution:
    def largestSubmatrix(self, matrix: List[List[int]]) -> int:
        heights = [0] * len(matrix[0])
        best = 0
        for row in matrix:
            for j, value in enumerate(row):
                heights[j] = heights[j] + 1 if value else 0
            for width, height in enumerate(sorted(heights, reverse=True), 1):
                best = max(best, width * height)
        return best
