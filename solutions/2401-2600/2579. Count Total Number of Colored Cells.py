class Solution:
    def coloredCells(self, n: int) -> int:
        # Ring r contributes 4r new cells for r from 1 through n-1.
        return 1 + 2 * n * (n - 1)
