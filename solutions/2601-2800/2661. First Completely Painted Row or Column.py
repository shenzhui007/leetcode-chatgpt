from typing import List


class Solution:
    def firstCompleteIndex(self, arr: List[int], mat: List[List[int]]) -> int:
        time = [0] * (len(arr) + 1)
        for i, value in enumerate(arr):
            time[value] = i
        rows = min(max(time[x] for x in row) for row in mat)
        cols = min(max(time[x] for x in col) for col in zip(*mat))
        return min(rows, cols)
