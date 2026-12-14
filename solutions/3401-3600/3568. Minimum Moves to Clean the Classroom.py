from typing import List


class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        from collections import deque
        m, n = len(classroom), len(classroom[0])
        bits = {}
        for i, row in enumerate(classroom):
            for j, c in enumerate(row):
                if c == "L":
                    bits[i, j] = 1 << len(bits)
                if c == "S":
                    start = i, j
        full = (1 << len(bits))-1
        q = deque([(*start, 0, energy, 0)])
        seen = {(*start, 0): energy}
        while q:
            i, j, mask, fuel, d = q.popleft()
            if mask == full:
                return d
            if not fuel:
                continue
            for a, b in ((i+1,j), (i-1,j), (i,j+1), (i,j-1)):
                if 0 <= a < m and 0 <= b < n and classroom[a][b] != "X":
                    left = energy if classroom[a][b] == "R" else fuel-1
                    key = (a, b, mask | bits.get((a, b), 0))
                    if left > seen.get(key, -1):
                        seen[key] = left
                        q.append((*key, left, d+1))
        return -1
