from collections import Counter
from itertools import product
from math import isqrt
from typing import List


class Solution:
    def mostFrequentPrime(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        counts = Counter()
        for i, j in product(range(m), range(n)):
            for di, dj in product((-1, 0, 1), repeat=2):
                if di == dj == 0:
                    continue
                r, c = i + di, j + dj
                value = mat[i][j]
                while 0 <= r < m and 0 <= c < n:
                    value = 10 * value + mat[r][c]
                    counts[value] += 1
                    r += di
                    c += dj

        def prime(x):
            return x % 2 and all(x % d for d in range(3, isqrt(x) + 1, 2))

        return max((x for x in counts if prime(x)), key=lambda x: (counts[x], x), default=-1)
