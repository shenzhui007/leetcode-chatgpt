from typing import List


class Solution:
    def countCells(self, grid: List[List[str]], pattern: str) -> int:
        m, n = len(grid), len(grid[0])
        pi = [0]*len(pattern)
        j = 0
        for i in range(1, len(pattern)):
            while j and pattern[j] != pattern[i]:
                j = pi[j-1]
            j += pattern[j] == pattern[i]
            pi[i] = j

        def covered(lines):
            from itertools import accumulate, chain
            diff = [0]*(m*n+1)
            j = 0
            for i, c in enumerate(chain.from_iterable(lines), 1):
                while j and pattern[j] != c:
                    j = pi[j-1]
                j += pattern[j] == c
                if j == len(pattern):
                    diff[i-j] += 1
                    diff[i] -= 1
                    j = pi[j-1]
            return list(accumulate(diff))

        a = covered(grid)
        b = covered(zip(*grid))
        return sum(a[i*n+j] > 0 and b[j*m+i] > 0 for i in range(m) for j in range(n))
