from typing import List

class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        cols = len(grid[0])
        previous = {(0, cols - 1): grid[0][0] + grid[0][-1]}
        for row in grid[1:]:
            current = {}
            for (left, right), score in previous.items():
                for a in range(max(0, left - 1), min(cols, left + 2)):
                    for b in range(max(0, right - 1), min(cols, right + 2)):
                        gain = row[a] + (row[b] if a != b else 0)
                        key = (a, b)
                        current[key] = max(current.get(key, -1), score + gain)
            previous = current
        return max(previous.values())
