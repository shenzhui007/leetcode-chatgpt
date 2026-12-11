from typing import List

class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        top = sum(grid[0])
        bottom = 0
        answer = float('inf')
        for a,b in zip(*grid):
            top -= a
            answer = min(answer,max(top,bottom))
            bottom += b
        return answer
