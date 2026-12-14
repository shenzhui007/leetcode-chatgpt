from typing import List

class Solution:
    def numSubmat(self, mat: List[List[int]]) -> int:
        heights = [0] * len(mat[0])
        result = 0
        for row in mat:
            stack = []
            ending_here = 0
            for col, value in enumerate(row):
                height = heights[col] + 1 if value else 0
                heights[col] = height
                widths = 1
                while stack and stack[-1][0] >= height:
                    previous, count = stack.pop()
                    ending_here -= previous * count
                    widths += count
                stack.append((height, widths))
                ending_here += height * widths
                result += ending_here
        return result
