from typing import List


class Solution:
    def createGrid(self, m: int, n: int, k: int) -> List[str]:
        if k == 1:
            return ["."*n]+["#"*(n-1)+"."]*(m-1)
        if min(m, n) == 1:
            return []
        if n < m:
            return ["".join(row) for row in zip(*self.createGrid(n, m, k))]
        if n >= k:
            return ["."*k+"#"*(n-k), "."*n]+["#"*(n-1)+"."]*(m-2)
        return ["..#", "...", "#.."] if m == n == 3 else []
