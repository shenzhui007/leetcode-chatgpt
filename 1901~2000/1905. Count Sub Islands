from typing import List

class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        rows, cols = len(grid2), len(grid2[0])
        answer = 0
        for r in range(rows):
            for c in range(cols):
                if grid2[r][c] != 1:
                    continue
                stack = [(r, c)]
                grid2[r][c] = 0
                valid = True
                while stack:
                    x, y = stack.pop()
                    if not grid1[x][y]:
                        valid = False
                    for a, b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                        if 0 <= a < rows and 0 <= b < cols and grid2[a][b]:
                            grid2[a][b] = 0
                            stack.append((a, b))
                answer += valid
        return answer
