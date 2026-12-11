from typing import List

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m,n = len(land),len(land[0])
        answer = []
        for r in range(m):
            for c in range(n):
                if not land[r][c] or (r and land[r-1][c]) or (c and land[r][c-1]):
                    continue
                y,x = r,c
                while y+1 < m and land[y+1][c]:
                    y += 1
                while x+1 < n and land[r][x+1]:
                    x += 1
                answer.append([r,c,y,x])
        return answer
