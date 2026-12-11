from typing import List


class Solution:
    def removeStones(self, stones: List[List[int]]) -> int:
        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for row, col in stones:
            a, b = find(row), find(~col)
            if a != b:
                parent[a] = b
        return len(stones) - len({find(row) for row, col in stones})
