from typing import List


class Solution:
    def countLocalMaximums(self, matrix: List[List[int]]) -> int:
        n, m = len(matrix), len(matrix[0])
        groups = [[] for _ in range(201)]
        for i, row in enumerate(matrix):
            for j, x in enumerate(row):
                groups[x].append((i, j))
        rows = [0]*n
        ans = 0
        for x in range(200, 0, -1):
            for i, j in groups[x]:
                mask = ((1 << (2*x+1))-1) << (j+200-x)
                inner = ((1 << (2*x-1))-1) << (j+200-x+1)
                for r in range(max(0, i-x), min(n, i+x+1)):
                    if rows[r] & (inner if abs(r-i) == x else mask):
                        break
                else:
                    ans += 1
            for i, j in groups[x]:
                rows[i] |= 1 << (j+200)
        return ans
