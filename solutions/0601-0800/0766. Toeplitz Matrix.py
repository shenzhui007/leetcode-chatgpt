from typing import List

class Solution:
    def isToeplitzMatrix(self, matrix: List[List[int]]) -> bool:
        # Check each element except the last row and last column
        for i in range(len(matrix) - 1):
            for j in range(len(matrix[0]) - 1):
                # Check if the current element is not equal to the element diagonally below it
                if matrix[i][j] != matrix[i + 1][j + 1]:
                    return False
        return True
