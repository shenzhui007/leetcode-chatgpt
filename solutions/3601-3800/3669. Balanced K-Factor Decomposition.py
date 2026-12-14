from typing import List


class Solution:
    def minDifference(self, n: int, k: int) -> List[int]:
        best = [1]*(k-1)+[n]

        def search(x, m, lo, path):
            nonlocal best
            if m == 1:
                if x-path[0] < best[-1]-best[0]:
                    best = path+[x]
                return
            i = lo
            while i**m <= x:
                if x%i == 0:
                    search(x//i, m-1, i, path+[i])
                i += 1

        search(n, k, 1, [])
        return best
