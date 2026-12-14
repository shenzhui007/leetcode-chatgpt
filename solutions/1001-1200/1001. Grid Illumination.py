from collections import Counter
from typing import List


class Solution:
    def gridIllumination(self, n: int, lamps: List[List[int]], queries: List[List[int]]) -> List[int]:
        active = set(map(tuple, lamps))
        rows, cols, diag, anti = Counter(), Counter(), Counter(), Counter()
        for r, c in active:
            rows[r] += 1
            cols[c] += 1
            diag[r-c] += 1
            anti[r+c] += 1
        ans = []
        for r, c in queries:
            ans.append(int(bool(rows[r] or cols[c] or diag[r-c] or anti[r+c])))
            for x in range(r-1, r+2):
                for y in range(c-1, c+2):
                    if (x, y) in active:
                        active.remove((x, y))
                        rows[x] -= 1
                        cols[y] -= 1
                        diag[x-y] -= 1
                        anti[x+y] -= 1
        return ans
