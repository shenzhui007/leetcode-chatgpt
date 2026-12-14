from typing import List


class Solution:
    def areSimilar(self, mat: List[List[int]], k: int) -> bool:
        n = len(mat[0])
        for i, row in enumerate(mat):
            shift = k if i % 2 == 0 else -k
            for j, value in enumerate(row):
                if row[(j + shift) % n] != value:
                    return False
        return True
