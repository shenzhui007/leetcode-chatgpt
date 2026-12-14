from typing import List

class Solution:
    def minSwaps(self, grid: List[List[int]]) -> int:
        trailing = []
        for row in grid:
            zeros = 0
            for value in reversed(row):
                if value == 1:
                    break
                zeros += 1
            trailing.append(zeros)

        swaps = 0
        size = len(grid)
        for i in range(size):
            needed = size - i - 1
            candidate = i
            while candidate < size and trailing[candidate] < needed:
                candidate += 1
            if candidate == size:
                return -1
            swaps += candidate - i
            trailing.insert(i, trailing.pop(candidate))
        return swaps
