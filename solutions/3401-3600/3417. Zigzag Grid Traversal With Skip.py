from typing import List


class Solution:
    def zigzagTraversal(self, grid: List[List[int]]) -> List[int]:
        ans = []
        for i, row in enumerate(grid):
            step = -1 if i%2 else 1
            ans.extend(row[::step][len(row)*i%2::2])
        return ans
