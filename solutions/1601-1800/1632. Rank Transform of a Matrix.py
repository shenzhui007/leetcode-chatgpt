from collections import defaultdict
from typing import List

class Solution:
    def matrixRankTransform(self, matrix: List[List[int]]) -> List[List[int]]:
        rows, cols = len(matrix), len(matrix[0])
        by_value = defaultdict(list)
        for r, row in enumerate(matrix):
            for c, value in enumerate(row):
                by_value[value].append((r, c))

        highest = [0] * (rows + cols)
        result = [[0] * cols for _ in matrix]
        for value in sorted(by_value):
            parent = {}

            def find(index):
                parent.setdefault(index, index)
                while index != parent[index]:
                    parent[index] = parent[parent[index]]
                    index = parent[index]
                return index

            positions = by_value[value]
            for r, c in positions:
                parent[find(r)] = find(rows + c)

            ranks = defaultdict(int)
            for r, c in positions:
                group = find(r)
                ranks[group] = max(ranks[group], highest[r] + 1, highest[rows + c] + 1)
            for r, c in positions:
                rank = ranks[find(r)]
                result[r][c] = highest[r] = highest[rows + c] = rank
        return result
