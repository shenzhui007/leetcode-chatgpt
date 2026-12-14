from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        rows, cols = len(heights), len(heights[0])

        def reachable(edge_row, edge_col):
            stack = [(edge_row, c) for c in range(cols)] + [(r, edge_col) for r in range(rows)]
            seen = set(stack)
            while stack:
                row, col = stack.pop()
                for r, c in ((row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)):
                    if (0 <= r < rows and 0 <= c < cols and (r, c) not in seen
                            and heights[r][c] >= heights[row][col]):
                        seen.add((r, c))
                        stack.append((r, c))
            return seen

        pacific = reachable(0, 0)
        atlantic = reachable(rows - 1, cols - 1)
        return [[r, c] for r in range(rows) for c in range(cols)
                if (r, c) in pacific and (r, c) in atlantic]
