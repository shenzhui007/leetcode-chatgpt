from typing import List

class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
        size = len(matrix)
        return (all(len(set(row)) == size for row in matrix)
                and all(len(set(col)) == size for col in zip(*matrix)))
