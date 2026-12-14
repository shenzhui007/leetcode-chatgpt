from collections import deque
from typing import List

class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]],
                    colConditions: List[List[int]]) -> List[List[int]]:
        def order(conditions):
            followers = [[] for _ in range(k + 1)]
            incoming = [0] * (k + 1)
            for before, after in conditions:
                followers[before].append(after)
                incoming[after] += 1
            ready = deque(value for value in range(1, k + 1) if incoming[value] == 0)
            result = []
            while ready:
                value = ready.popleft()
                result.append(value)
                for after in followers[value]:
                    incoming[after] -= 1
                    if incoming[after] == 0:
                        ready.append(after)
            return result

        rows, cols = order(rowConditions), order(colConditions)
        if len(rows) != k or len(cols) != k:
            return []
        column_of = [0] * (k + 1)
        for column, value in enumerate(cols):
            column_of[value] = column
        matrix = [[0] * k for _ in range(k)]
        for row, value in enumerate(rows):
            matrix[row][column_of[value]] = value
        return matrix
