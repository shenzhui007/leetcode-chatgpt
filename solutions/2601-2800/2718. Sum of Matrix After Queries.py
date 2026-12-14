from typing import List


class Solution:
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        fixed = [set(), set()]
        total = 0
        for kind, index, value in reversed(queries):
            if index not in fixed[kind]:
                total += value * (n - len(fixed[1 - kind]))
                fixed[kind].add(index)
        return total
